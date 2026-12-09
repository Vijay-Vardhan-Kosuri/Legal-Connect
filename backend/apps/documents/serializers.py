"""Serializers for CaseDocument, DocumentVersion, and DocumentAccessLog."""
from rest_framework import serializers
from .models import CaseDocument, DocumentAccessLog, DocumentVersion


class DocumentVersionSerializer(serializers.ModelSerializer):
    uploaded_by_name = serializers.CharField(source="uploaded_by.full_name", read_only=True, default="System")

    class Meta:
        model = DocumentVersion
        fields = [
            "id",
            "version_number",
            "file",
            "file_name",
            "file_size",
            "mime_type",
            "uploaded_by",
            "uploaded_by_name",
            "change_notes",
            "created_at",
        ]
        read_only_fields = ["version_number", "file_name", "file_size", "uploaded_by", "created_at"]


class CaseDocumentSerializer(serializers.ModelSerializer):
    case_number = serializers.CharField(source="case.case_number", read_only=True)
    uploaded_by_name = serializers.CharField(source="uploaded_by.full_name", read_only=True, default="System")
    versions = DocumentVersionSerializer(many=True, read_only=True)

    class Meta:
        model = CaseDocument
        fields = [
            "id",
            "case",
            "case_number",
            "title",
            "category",
            "description",
            "uploaded_by",
            "uploaded_by_name",
            "current_version",
            "is_internal_only",
            "versions",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["uploaded_by", "current_version", "created_at", "updated_at"]


class DocumentAccessLogSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source="user.email", read_only=True, default=None)

    class Meta:
        model = DocumentAccessLog
        fields = ["id", "document", "user", "user_email", "action", "ip_address", "accessed_at"]
