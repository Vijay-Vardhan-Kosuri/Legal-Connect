"""Serializers for lawyers, specializations, and credentials."""
from rest_framework import serializers
from .models import LawyerCredential, LawyerProfile, LawyerSpecialization


class LawyerSpecializationSerializer(serializers.ModelSerializer):
    class Meta:
        model = LawyerSpecialization
        fields = ["id", "name", "slug", "description", "is_active"]


class LawyerCredentialSerializer(serializers.ModelSerializer):
    class Meta:
        model = LawyerCredential
        fields = [
            "id",
            "lawyer",
            "title",
            "issuing_authority",
            "credential_number",
            "issued_year",
            "document",
            "is_verified",
            "created_at",
        ]
        read_only_fields = ["lawyer", "is_verified", "created_at"]


class LawyerProfileSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source="user.id", read_only=True)
    full_name = serializers.CharField(source="user.full_name", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)
    phone = serializers.CharField(source="user.phone", read_only=True)
    specializations = LawyerSpecializationSerializer(many=True, read_only=True)
    specialization_ids = serializers.PrimaryKeyRelatedField(
        queryset=LawyerSpecialization.objects.all(),
        many=True,
        write_only=True,
        required=False,
        source="specializations",
    )
    credentials = LawyerCredentialSerializer(many=True, read_only=True)

    class Meta:
        model = LawyerProfile
        fields = [
            "id",
            "user_id",
            "full_name",
            "email",
            "phone",
            "bar_registration_number",
            "headline",
            "bio",
            "specializations",
            "specialization_ids",
            "years_of_experience",
            "consultation_fee",
            "city",
            "state",
            "courts_practicing",
            "languages",
            "offers_online",
            "offers_in_person",
            "is_available",
            "verification_status",
            "verification_notes",
            "average_rating",
            "total_reviews",
            "credentials",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "verification_status",
            "verification_notes",
            "average_rating",
            "total_reviews",
            "created_at",
            "updated_at",
        ]
