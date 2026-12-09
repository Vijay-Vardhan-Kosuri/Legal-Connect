"""Views for authentication, profile management, and user administration."""
from django.utils import timezone
from rest_framework import generics, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from apps.audit.services import log_audit_event
from apps.permissions.permissions import IsAdminOrSuperAdmin, IsActiveVerifiedUser
from .models import EmailVerificationToken, PasswordResetToken, User, UserProfile
from .serializers import (
    AdminUserCreateUpdateSerializer,
    ChangePasswordSerializer,
    ForgotPasswordSerializer,
    LoginSerializer,
    RegisterSerializer,
    ResetPasswordSerializer,
    UserProfileSerializer,
    UserSerializer,
)


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        log_audit_event(
            actor=user,
            action="USER_REGISTERED",
            resource_type="User",
            resource_id=str(user.id),
            details={"role": user.role.name if user.role else None},
            status_code=201,
            request=request,
        )
        return Response(
            {
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "user": UserSerializer(user).data,
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        user = User.objects.get(id=data["user"]["id"])
        user.last_login = timezone.now()
        user.save(update_fields=["last_login"])
        log_audit_event(
            actor=user,
            action="USER_LOGIN",
            resource_type="User",
            resource_id=str(user.id),
            request=request,
        )
        return Response(data, status=status.HTTP_200_OK)


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        refresh_token = request.data.get("refresh")
        if refresh_token:
            try:
                token = RefreshToken(refresh_token)
                token.blacklist()
            except Exception:
                pass
        log_audit_event(
            actor=request.user,
            action="USER_LOGOUT",
            resource_type="User",
            resource_id=str(request.user.id),
            request=request,
        )
        return Response({"detail": "Logged out successfully."}, status=status.HTTP_200_OK)


class VerifyEmailView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        token_val = request.data.get("token")
        if not token_val:
            return Response({"detail": "Token is required."}, status=status.HTTP_400_BAD_REQUEST)
        token_obj = EmailVerificationToken.objects.filter(token=token_val).select_related("user").first()
        if not token_obj or not token_obj.is_valid:
            return Response({"detail": "Invalid or expired verification token."}, status=status.HTTP_400_BAD_REQUEST)
        token_obj.is_used = True
        token_obj.save(update_fields=["is_used"])
        token_obj.user.is_verified = True
        token_obj.user.save(update_fields=["is_verified"])
        return Response({"detail": "Email verified successfully."})


class ForgotPasswordView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ForgotPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data["email"].strip().lower()
        user = User.objects.filter(email__iexact=email).first()
        if user:
            token_obj = PasswordResetToken.objects.create(user=user)
            return Response(
                {
                    "detail": "If an account exists, a password reset link has been sent.",
                    "reset_token_preview": str(token_obj.token),
                }
            )
        return Response({"detail": "If an account exists, a password reset link has been sent."})


class ResetPasswordView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ResetPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        token_obj = PasswordResetToken.objects.filter(
            token=serializer.validated_data["token"]
        ).select_related("user").first()
        if not token_obj or not token_obj.is_valid:
            return Response({"detail": "Invalid or expired reset token."}, status=status.HTTP_400_BAD_REQUEST)
        token_obj.is_used = True
        token_obj.save(update_fields=["is_used"])
        token_obj.user.set_password(serializer.validated_data["new_password"])
        token_obj.user.save(update_fields=["password"])
        log_audit_event(
            actor=token_obj.user,
            action="PASSWORD_RESET",
            resource_type="User",
            resource_id=str(token_obj.user.id),
            request=request,
        )
        return Response({"detail": "Password has been reset successfully."})


class MeView(generics.RetrieveUpdateAPIView):
    permission_classes = [IsActiveVerifiedUser]
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user

    def patch(self, request, *args, **kwargs):
        user = request.user
        for field in ("first_name", "last_name", "phone"):
            if field in request.data:
                setattr(user, field, request.data[field])
        user.save()
        profile, _ = UserProfile.objects.get_or_create(user=user)
        profile_data = request.data.get("profile", request.data)
        prof_serializer = UserProfileSerializer(profile, data=profile_data, partial=True)
        prof_serializer.is_valid(raise_exception=True)
        prof_serializer.save()
        return Response(UserSerializer(user).data)


class ChangePasswordView(APIView):
    permission_classes = [IsActiveVerifiedUser]

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        if not request.user.check_password(serializer.validated_data["current_password"]):
            return Response({"detail": "Current password is incorrect."}, status=status.HTTP_400_BAD_REQUEST)
        request.user.set_password(serializer.validated_data["new_password"])
        request.user.save(update_fields=["password"])
        return Response({"detail": "Password updated successfully."})


class UserManagementViewSet(viewsets.ModelViewSet):
    """Admin and Super Admin user management."""

    queryset = User.objects.select_related("role", "profile").all()
    permission_classes = [IsAdminOrSuperAdmin]
    filterset_fields = ["is_active", "is_verified", "is_suspended", "role__name"]
    search_fields = ["email", "first_name", "last_name", "phone"]
    ordering_fields = ["created_at", "email", "last_login"]

    def get_serializer_class(self):
        if self.action in ("create", "update", "partial_update"):
            return AdminUserCreateUpdateSerializer
        return UserSerializer

    @action(detail=True, methods=["post"], url_path="suspend")
    def suspend(self, request, pk=None):
        user = self.get_object()
        if user.id == request.user.id:
            return Response({"detail": "Cannot suspend your own account."}, status=status.HTTP_400_BAD_REQUEST)
        user.is_suspended = True
        user.suspension_reason = request.data.get("reason", "Suspended by administrator.")
        user.save(update_fields=["is_suspended", "suspension_reason"])
        log_audit_event(
            actor=request.user,
            action="USER_SUSPENDED",
            resource_type="User",
            resource_id=str(user.id),
            details={"reason": user.suspension_reason},
            request=request,
        )
        return Response(UserSerializer(user).data)

    @action(detail=True, methods=["post"], url_path="activate")
    def activate(self, request, pk=None):
        user = self.get_object()
        user.is_suspended = False
        user.is_active = True
        user.suspension_reason = ""
        user.save(update_fields=["is_suspended", "is_active", "suspension_reason"])
        log_audit_event(
            actor=request.user,
            action="USER_ACTIVATED",
            resource_type="User",
            resource_id=str(user.id),
            request=request,
        )
        return Response(UserSerializer(user).data)
