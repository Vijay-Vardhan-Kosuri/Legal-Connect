"""Views for Case management with strict object-level RBAC."""
from django.db.models import Q
from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from apps.audit.services import log_audit_event
from apps.lawyers.models import LawyerProfile
from apps.permissions.models import RoleChoices
from apps.permissions.permissions import (
    CanAccessCase,
    IsActiveVerifiedUser,
    IsAdminOrSuperAdmin,
    get_user_role_name,
    require_roles,
)
from .models import Case, CaseAssignment, CaseCategory, CaseStatus, CaseUpdate
from .serializers import (
    CaseAssignmentSerializer,
    CaseCategorySerializer,
    CaseNoteSerializer,
    CaseSerializer,
)


class CaseCategoryViewSet(viewsets.ModelViewSet):
    queryset = CaseCategory.objects.filter(is_active=True)
    serializer_class = CaseCategorySerializer
    pagination_class = None

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [AllowAny()]
        return [IsAdminOrSuperAdmin()]


class CaseViewSet(viewsets.ModelViewSet):
    queryset = Case.objects.select_related(
        "category", "client__user", "primary_lawyer__user"
    ).prefetch_related("assignments__user", "updates__updated_by").all()
    serializer_class = CaseSerializer
    permission_classes = [IsActiveVerifiedUser, CanAccessCase]
    filterset_fields = ["status", "priority", "category", "primary_lawyer", "client"]
    search_fields = ["case_number", "title", "description", "court_name", "opposing_party_name"]
    ordering_fields = ["created_at", "updated_at", "next_deadline", "priority"]

    def get_queryset(self):
        qs = super().get_queryset()
        role_name = get_user_role_name(self.request.user)
        if role_name in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN):
            return qs
        if role_name in (RoleChoices.RECEPTIONIST, RoleChoices.FINANCE_MANAGER):
            return qs.none()
        if role_name == RoleChoices.LAWYER:
            return qs.filter(
                Q(primary_lawyer__user=self.request.user)
                | Q(assignments__user=self.request.user, assignments__is_active=True)
            ).distinct()
        if role_name == RoleChoices.CLIENT:
            return qs.filter(client__user=self.request.user)
        if role_name == RoleChoices.LEGAL_ASSISTANT:
            return qs.filter(assignments__user=self.request.user, assignments__is_active=True).distinct()
        return qs.none()

    def get_permissions(self):
        if self.action == "create":
            return [require_roles(RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN, RoleChoices.LAWYER)()]
        return [IsActiveVerifiedUser(), CanAccessCase()]

    def perform_create(self, serializer):
        role_name = get_user_role_name(self.request.user)
        primary_lawyer = serializer.validated_data.get("primary_lawyer")
        if role_name == RoleChoices.LAWYER and not primary_lawyer:
            primary_lawyer = LawyerProfile.objects.filter(user=self.request.user).first()
        case = serializer.save(created_by=self.request.user, primary_lawyer=primary_lawyer)
        CaseUpdate.objects.create(
            case=case,
            updated_by=self.request.user,
            previous_status="",
            new_status=case.status,
            summary="Case registered in LegalConnect",
        )
        log_audit_event(
            actor=self.request.user,
            action="CASE_CREATED",
            resource_type="Case",
            resource_id=case.case_number,
            request=self.request,
        )

    @action(detail=True, methods=["post"], url_path="update-status")
    def update_status(self, request, pk=None):
        case = self.get_object()
        new_status = request.data.get("status")
        if new_status not in CaseStatus.values:
            return Response({"detail": "Invalid case status."}, status=status.HTTP_400_BAD_REQUEST)
        prev = case.status
        case.status = new_status
        if "progress_percentage" in request.data:
            case.progress_percentage = min(100, max(0, int(request.data["progress_percentage"])))
        if new_status in (CaseStatus.CLOSED, CaseStatus.ARCHIVED) and not case.closed_at:
            case.closed_at = timezone.now()
        case.save()
        CaseUpdate.objects.create(
            case=case,
            updated_by=request.user,
            previous_status=prev,
            new_status=new_status,
            summary=request.data.get("summary", f"Status updated to {new_status}"),
            details=request.data.get("details", ""),
        )
        return Response(CaseSerializer(case).data)

    @action(detail=True, methods=["get", "post"], url_path="notes")
    def notes(self, request, pk=None):
        case = self.get_object()
        role_name = get_user_role_name(request.user)
        if request.method == "GET":
            qs = case.notes.all()
            if role_name == RoleChoices.CLIENT:
                qs = qs.filter(is_internal=False)
            return Response(CaseNoteSerializer(qs, many=True).data)
        serializer = CaseNoteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        note = serializer.save(case=case, author=request.user)
        return Response(CaseNoteSerializer(note).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"], url_path="assign")
    def assign(self, request, pk=None):
        case = self.get_object()
        role_name = get_user_role_name(request.user)
        if role_name not in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN, RoleChoices.LAWYER):
            return Response({"detail": "Not authorized to assign users to cases."}, status=status.HTTP_403_FORBIDDEN)
        serializer = CaseAssignmentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        assignment, _ = CaseAssignment.objects.update_or_create(
            case=case,
            user=serializer.validated_data["user"],
            defaults={
                "role_in_case": serializer.validated_data.get("role_in_case", "LEGAL_ASSISTANT"),
                "assigned_by": request.user,
                "is_active": True,
            },
        )
        return Response(CaseAssignmentSerializer(assignment).data, status=status.HTTP_201_CREATED)
