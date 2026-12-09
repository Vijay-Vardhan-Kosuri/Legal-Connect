"""Serializers for Case management."""
from rest_framework import serializers
from .models import Case, CaseAssignment, CaseCategory, CaseNote, CaseUpdate


class CaseCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = CaseCategory
        fields = ["id", "name", "slug", "description", "is_active"]


class CaseAssignmentSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source="user.full_name", read_only=True)
    user_email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = CaseAssignment
        fields = [
            "id",
            "case",
            "user",
            "user_name",
            "user_email",
            "role_in_case",
            "assigned_by",
            "is_active",
            "assigned_at",
        ]
        read_only_fields = ["case", "assigned_by", "assigned_at"]


class CaseNoteSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source="author.full_name", read_only=True, default="System")

    class Meta:
        model = CaseNote
        fields = ["id", "case", "author", "author_name", "title", "content", "is_internal", "created_at"]
        read_only_fields = ["case", "author", "created_at"]


class CaseUpdateSerializer(serializers.ModelSerializer):
    updated_by_name = serializers.CharField(source="updated_by.full_name", read_only=True, default="System")

    class Meta:
        model = CaseUpdate
        fields = [
            "id", "case", "updated_by", "updated_by_name",
            "previous_status", "new_status", "summary", "details", "created_at",
        ]


class CaseSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    client_name = serializers.CharField(source="client.user.full_name", read_only=True)
    primary_lawyer_name = serializers.CharField(
        source="primary_lawyer.user.full_name", read_only=True, default=None
    )
    assignments = CaseAssignmentSerializer(many=True, read_only=True)
    updates = CaseUpdateSerializer(many=True, read_only=True)

    class Meta:
        model = Case
        fields = [
            "id",
            "case_number",
            "title",
            "category",
            "category_name",
            "subcategory",
            "description",
            "client",
            "client_name",
            "primary_lawyer",
            "primary_lawyer_name",
            "status",
            "priority",
            "court_name",
            "opposing_party_name",
            "opposing_counsel",
            "opposing_party_notes",
            "filing_date",
            "next_deadline",
            "progress_percentage",
            "is_confidential",
            "closed_at",
            "assignments",
            "updates",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["case_number", "closed_at", "created_at", "updated_at"]
