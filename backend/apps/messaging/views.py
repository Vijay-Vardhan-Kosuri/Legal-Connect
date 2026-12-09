"""Views for Conversation and Message threads."""
from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from apps.permissions.permissions import IsActiveVerifiedUser
from .models import Conversation, MessageAttachment
from .serializers import ConversationSerializer, MessageSerializer


class ConversationViewSet(viewsets.ModelViewSet):
    queryset = Conversation.objects.prefetch_related("participants", "messages__sender").all()
    serializer_class = ConversationSerializer
    permission_classes = [IsActiveVerifiedUser]

    def get_queryset(self):
        return super().get_queryset().filter(participants=self.request.user)

    def perform_create(self, serializer):
        conv = serializer.save()
        if not conv.participants.filter(id=self.request.user.id).exists():
            conv.participants.add(self.request.user)

    @action(detail=True, methods=["get", "post"], url_path="messages")
    def messages(self, request, pk=None):
        conv = self.get_object()
        if request.method == "GET":
            msgs = conv.messages.select_related("sender").prefetch_related("attachments").all()
            return Response(MessageSerializer(msgs, many=True).data)

        serializer = MessageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        msg = serializer.save(conversation=conv, sender=request.user)
        uploaded_file = request.FILES.get("attachment")
        if uploaded_file:
            MessageAttachment.objects.create(
                message=msg,
                file=uploaded_file,
                file_name=uploaded_file.name,
                file_size=uploaded_file.size,
            )
        conv.save(update_fields=["updated_at"])
        return Response(MessageSerializer(msg).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"], url_path="mark-read")
    def mark_read(self, request, pk=None):
        conv = self.get_object()
        updated = conv.messages.filter(is_read=False).exclude(sender=request.user).update(
            is_read=True, read_at=timezone.now()
        )
        return Response({"marked_read": updated})
