"""Serializers for authentication, registration, profiles, and user administration."""
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from apps.permissions.models import Role, RoleChoices
from apps.permissions.services import seed_roles_and_permissions
from .models import EmailVerificationToken, User, UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = [
            "avatar_url",
            "bio",
            "address",
            "city",
            "state",
            "country",
            "postal_code",
            "date_of_birth",
            "timezone",
            "preferred_language",
            "notification_preferences",
        ]


class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(read_only=True)
    role_name = serializers.CharField(source="role.name", read_only=True, default=None)
    role_display = serializers.CharField(source="role.display_name", read_only=True, default=None)
    full_name = serializers.CharField(read_only=True)
    permissions = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "username",
            "first_name",
            "last_name",
            "full_name",
            "phone",
            "role",
            "role_name",
            "role_display",
            "permissions",
            "is_active",
            "is_verified",
            "is_suspended",
            "suspension_reason",
            "date_joined",
            "last_login",
            "profile",
        ]
        read_only_fields = ["id", "date_joined", "last_login"]

    def get_permissions(self, obj):
        if obj.is_superuser:
            return ["*"]
        if not obj.role:
            return []
        return list(obj.role.permissions.values_list("codename", flat=True))


class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)
    first_name = serializers.CharField(max_length=100)
    last_name = serializers.CharField(max_length=100)
    phone = serializers.CharField(max_length=20, required=False, allow_blank=True, default="")
    role = serializers.ChoiceField(
        choices=[RoleChoices.CLIENT, RoleChoices.LAWYER],
        default=RoleChoices.CLIENT,
    )
    bar_registration_number = serializers.CharField(
        max_length=80, required=False, allow_blank=True, default=""
    )
    city = serializers.CharField(max_length=100, required=False, allow_blank=True, default="")

    def validate_email(self, value):
        normalized = value.strip().lower()
        if User.objects.filter(email__iexact=normalized).exists():
            raise serializers.ValidationError("An account with this email already exists.")
        return normalized

    def validate_password(self, value):
        validate_password(value)
        return value

    @transaction.atomic
    def create(self, validated_data):
        role_code = validated_data.pop("role", RoleChoices.CLIENT)
        bar_number = validated_data.pop("bar_registration_number", "")
        city = validated_data.pop("city", "")

        role = Role.objects.filter(name=role_code).first()
        if not role:
            roles = seed_roles_and_permissions()
            role = roles.get(role_code)

        user = User.objects.create_user(
            email=validated_data["email"],
            password=validated_data["password"],
            first_name=validated_data["first_name"],
            last_name=validated_data["last_name"],
            phone=validated_data.get("phone", ""),
            role=role,
            is_verified=False,
        )
        UserProfile.objects.create(user=user, city=city)
        EmailVerificationToken.objects.create(user=user)

        if role_code == RoleChoices.LAWYER:
            from apps.lawyers.models import LawyerProfile

            LawyerProfile.objects.create(
                user=user,
                bar_registration_number=bar_number or f"BAR-{user.id:05d}",
                city=city or "New Delhi",
            )
        else:
            from apps.clients.models import ClientProfile

            ClientProfile.objects.create(user=user, city=city)

        return user


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get("email", "").strip().lower()
        password = attrs.get("password", "")
        user = authenticate(username=email, password=password)
        if not user:
            raise serializers.ValidationError("Invalid email or password.")
        if not user.is_active:
            raise serializers.ValidationError("This account is inactive.")
        if user.is_suspended:
            raise serializers.ValidationError("This account has been suspended.")
        refresh = RefreshToken.for_user(user)
        return {
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": UserSerializer(user).data,
        }


class ChangePasswordSerializer(serializers.Serializer):
    current_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, min_length=8)

    def validate_new_password(self, value):
        validate_password(value)
        return value


class ForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()


class ResetPasswordSerializer(serializers.Serializer):
    token = serializers.UUIDField()
    new_password = serializers.CharField(write_only=True, min_length=8)

    def validate_new_password(self, value):
        validate_password(value)
        return value


class AdminUserCreateUpdateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False, min_length=8)
    role_name = serializers.ChoiceField(choices=RoleChoices.choices, required=False)

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "phone",
            "password",
            "role",
            "role_name",
            "is_active",
            "is_verified",
            "is_suspended",
            "suspension_reason",
        ]

    @transaction.atomic
    def create(self, validated_data):
        role_name = validated_data.pop("role_name", None)
        password = validated_data.pop("password", None) or "TempPass@123"
        role = validated_data.pop("role", None)
        if role_name and not role:
            role = Role.objects.filter(name=role_name).first()
            if not role:
                role = seed_roles_and_permissions().get(role_name)
        user = User.objects.create_user(password=password, role=role, **validated_data)
        UserProfile.objects.get_or_create(user=user)
        return user

    def update(self, instance, validated_data):
        role_name = validated_data.pop("role_name", None)
        password = validated_data.pop("password", None)
        if role_name:
            role = Role.objects.filter(name=role_name).first()
            if role:
                instance.role = role
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance
