"""Serializers for Conversation, Message, and MessageAttachment."""
from rest_framework import serializers
from .models import Conversation, Message, MessageAttachment


class MessageAttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = MessageAttachment
        fields = ["id", "file", "file_name", "file_size", "uploaded_at"]


class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.CharField(source="sender.full_name", read_only=True)
    sender_email = serializers.EmailField(source="sender.email", read_only=True)
    attachments = MessageAttachmentSerializer(many=True, read_only=True)

    class Meta:
        model = Message
        fields = [
            "id",
            "conversation",
            "sender",
            "sender_name",
            "sender_email",
            "body",
            "is_read",
            "read_at",
            "attachments",
            "created_at",
        ]
        read_only_fields = ["conversation", "sender", "is_read", "read_at", "created_at"]


class ConversationSerializer(serializers.ModelSerializer):
    participant_details = serializers.SerializerMethodField()
    last_message = serializers.SerializerMethodField()
    unread_count = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = [
            "id",
            "subject",
            "participants",
            "participant_details",
            "case",
            "appointment",
            "last_message",
            "unread_count",
            "created_at",
            "updated_at",
        ]

    def get_participant_details(self, obj):
        return [
            {"id": u.id, "full_name": u.full_name, "email": u.email, "role": u.role.name if u.role else None}
            for u in obj.participants.all()
        ]

    def get_last_message(self, obj):
        msg = obj.messages.last()
        return MessageSerializer(msg).data if msg else None

    def get_unread_count(self, obj):
        request = self.context.get("request")
        if not request or not request.user.is_authenticated:
            return 0
        return obj.messages.filter(is_read=False).exclude(sender=request.user).count()
