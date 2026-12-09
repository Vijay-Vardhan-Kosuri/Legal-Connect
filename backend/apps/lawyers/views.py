"""Views for lawyer directory, profile management, and admin verification."""
from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from apps.audit.services import log_audit_event
from apps.permissions.models import RoleChoices
from apps.permissions.permissions import IsAdminOrSuperAdmin, IsLawyer, get_user_role_name
from .models import LawyerProfile, LawyerSpecialization, VerificationStatus
from .serializers import (
    LawyerCredentialSerializer,
    LawyerProfileSerializer,
    LawyerSpecializationSerializer,
)


class LawyerSpecializationViewSet(viewsets.ModelViewSet):
    queryset = LawyerSpecialization.objects.filter(is_active=True)
    serializer_class = LawyerSpecializationSerializer
    pagination_class = None

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [AllowAny()]
        return [IsAdminOrSuperAdmin()]


class LawyerProfileViewSet(viewsets.ModelViewSet):
    """Lawyer discovery directory and verification workflow."""

    queryset = LawyerProfile.objects.select_related("user").prefetch_related("specializations", "credentials").all()
    serializer_class = LawyerProfileSerializer
    filterset_fields = ["verification_status", "city", "is_available", "offers_online", "offers_in_person"]
    search_fields = ["user__first_name", "user__last_name", "bar_registration_number", "city", "headline"]
    ordering_fields = ["consultation_fee", "years_of_experience", "average_rating", "created_at"]

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [AllowAny()]
        if self.action in ("verify", "pending"):
            return [IsAdminOrSuperAdmin()]
        return [IsLawyer()]

    def get_queryset(self):
        qs = super().get_queryset()
        role_name = get_user_role_name(self.request.user)
        if self.action == "list" and role_name not in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN):
            if self.request.query_params.get("include_all") != "true":
                qs = qs.filter(verification_status=VerificationStatus.APPROVED)
        spec = self.request.query_params.get("specialization")
        if spec:
            qs = qs.filter(specializations__slug=spec)
        min_exp = self.request.query_params.get("min_experience")
        if min_exp and min_exp.isdigit():
            qs = qs.filter(years_of_experience__gte=int(min_exp))
        max_fee = self.request.query_params.get("max_fee")
        if max_fee:
            try:
                qs = qs.filter(consultation_fee__lte=float(max_fee))
            except ValueError:
                pass
        return qs.distinct()

    @action(detail=False, methods=["get", "patch"], permission_classes=[IsLawyer], url_path="me")
    def me(self, request):
        profile, _ = LawyerProfile.objects.get_or_create(
            user=request.user,
            defaults={"bar_registration_number": f"BAR-{request.user.id:05d}"},
        )
        if request.method == "GET":
            return Response(LawyerProfileSerializer(profile).data)
        serializer = LawyerProfileSerializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @action(detail=False, methods=["get"], permission_classes=[IsAdminOrSuperAdmin], url_path="pending")
    def pending(self, request):
        qs = LawyerProfile.objects.filter(verification_status=VerificationStatus.PENDING).select_related("user")
        serializer = LawyerProfileSerializer(qs, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["post"], permission_classes=[IsAdminOrSuperAdmin], url_path="verify")
    def verify(self, request, pk=None):
        lawyer = self.get_object()
        decision = request.data.get("status", VerificationStatus.APPROVED)
        if decision not in (VerificationStatus.APPROVED, VerificationStatus.REJECTED):
            return Response({"detail": "Invalid verification status."}, status=status.HTTP_400_BAD_REQUEST)
        lawyer.verification_status = decision
        lawyer.verification_notes = request.data.get("notes", "")
        lawyer.verified_by = request.user
        lawyer.verified_at = timezone.now()
        lawyer.save()
        if decision == VerificationStatus.APPROVED:
            lawyer.credentials.update(is_verified=True)
        log_audit_event(
            actor=request.user,
            action=f"LAWYER_{decision}",
            resource_type="LawyerProfile",
            resource_id=str(lawyer.id),
            details={"notes": lawyer.verification_notes},
            request=request,
        )
        return Response(LawyerProfileSerializer(lawyer).data)

    @action(detail=False, methods=["post"], permission_classes=[IsLawyer], url_path="credentials")
    def add_credential(self, request):
        profile = LawyerProfile.objects.get(user=request.user)
        serializer = LawyerCredentialSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        cred = serializer.save(lawyer=profile)
        return Response(LawyerCredentialSerializer(cred).data, status=status.HTTP_201_CREATED)
