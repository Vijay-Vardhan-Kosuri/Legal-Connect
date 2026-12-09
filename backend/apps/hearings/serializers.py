"""Serializers for Hearing management."""
from rest_framework import serializers
from .models import Hearing


class HearingSerializer(serializers.ModelSerializer):
    case_number = serializers.CharField(source="case.case_number", read_only=True)
    case_title = serializers.CharField(source="case.title", read_only=True)

    class Meta:
        model = Hearing
        fields = [
            "id",
            "case",
            "case_number",
            "case_title",
            "title",
            "hearing_date",
            "hearing_time",
            "court_name",
            "courtroom",
            "judge_name",
            "status",
            "notes",
            "outcome",
            "next_hearing_date",
            "reminder_sent",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["reminder_sent", "created_at", "updated_at"]
