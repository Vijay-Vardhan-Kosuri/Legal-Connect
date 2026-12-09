"""Views for secure document upload, versioning, download, and access auditing."""
from django.db import transaction
from django.db.models import Q
from django.http import FileResponse
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response
from apps.audit.services import get_client_ip, log_audit_event
from apps.permissions.models import RoleChoices
from apps.permissions.permissions import (
    CanAccessDocument,
    IsActiveVerifiedUser,
    get_user_role_name,
)
from .models import CaseDocument, DocumentAccessLog, DocumentVersion
from .serializers import CaseDocumentSerializer, DocumentAccessLogSerializer, DocumentVersionSerializer


class CaseDocumentViewSet(viewsets.ModelViewSet):
    queryset = CaseDocument.objects.select_related("case", "uploaded_by").prefetch_related("versions").all()
    serializer_class = CaseDocumentSerializer
    permission_classes = [IsActiveVerifiedUser, CanAccessDocument]
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    filterset_fields = ["case", "category", "is_internal_only"]
    search_fields = ["title", "description", "case__case_number"]

    def get_queryset(self):
        qs = super().get_queryset()
        role_name = get_user_role_name(self.request.user)
        if role_name in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN):
            return qs
        if role_name in (RoleChoices.RECEPTIONIST, RoleChoices.FINANCE_MANAGER):
            return qs.filter(explicit_shared_users=self.request.user)
        if role_name == RoleChoices.LAWYER:
            return qs.filter(
                Q(case__primary_lawyer__user=self.request.user)
                | Q(case__assignments__user=self.request.user, case__assignments__is_active=True)
            ).distinct()
        if role_name == RoleChoices.CLIENT:
            return qs.filter(case__client__user=self.request.user, is_internal_only=False)
        if role_name == RoleChoices.LEGAL_ASSISTANT:
            return qs.filter(
                case__assignments__user=self.request.user, case__assignments__is_active=True
            ).distinct()
        return qs.none()

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        role_name = get_user_role_name(request.user)
        if role_name in (RoleChoices.RECEPTIONIST, RoleChoices.FINANCE_MANAGER):
            return Response({"detail": "Not authorized to upload case documents."}, status=status.HTTP_403_FORBIDDEN)

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        doc = serializer.save(uploaded_by=request.user, current_version=1)

        uploaded_file = request.FILES.get("file")
        if uploaded_file:
            ver = DocumentVersion(
                document=doc,
                version_number=1,
                file=uploaded_file,
                file_name=uploaded_file.name,
                file_size=uploaded_file.size,
                mime_type=getattr(uploaded_file, "content_type", ""),
                uploaded_by=request.user,
                change_notes=request.data.get("change_notes", "Initial upload"),
            )
            ver.full_clean()
            ver.save()

        DocumentAccessLog.objects.create(
            document=doc,
            user=request.user,
            action="UPLOAD",
            ip_address=get_client_ip(request),
        )
        log_audit_event(
            actor=request.user,
            action="DOCUMENT_UPLOADED",
            resource_type="CaseDocument",
            resource_id=str(doc.id),
            request=request,
        )
        return Response(CaseDocumentSerializer(doc).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"], url_path="new-version")
    @transaction.atomic
    def upload_version(self, request, pk=None):
        doc = self.get_object()
        uploaded_file = request.FILES.get("file")
        if not uploaded_file:
            return Response({"detail": "File is required."}, status=status.HTTP_400_BAD_REQUEST)
        next_ver = doc.current_version + 1
        ver = DocumentVersion(
            document=doc,
            version_number=next_ver,
            file=uploaded_file,
            file_name=uploaded_file.name,
            file_size=uploaded_file.size,
            mime_type=getattr(uploaded_file, "content_type", ""),
            uploaded_by=request.user,
            change_notes=request.data.get("change_notes", f"Version {next_ver}"),
        )
        ver.full_clean()
        ver.save()
        doc.current_version = next_ver
        doc.save(update_fields=["current_version", "updated_at"])
        return Response(DocumentVersionSerializer(ver).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["get"], url_path="download")
    def download(self, request, pk=None):
        doc = self.get_object()
        latest = doc.versions.first()
        DocumentAccessLog.objects.create(
            document=doc,
            user=request.user,
            action="DOWNLOAD",
            ip_address=get_client_ip(request),
        )
        if not latest or not latest.file:
            return Response({"detail": "No file attached to this document."}, status=status.HTTP_404_NOT_FOUND)
        return FileResponse(latest.file.open("rb"), as_attachment=True, filename=latest.file_name)

    @action(detail=True, methods=["get"], url_path="access-logs")
    def access_logs(self, request, pk=None):
        doc = self.get_object()
        logs = doc.access_logs.select_related("user").all()
        return Response(DocumentAccessLogSerializer(logs, many=True).data)
