"""Serializers and views for appointment-linked Reviews."""
from rest_framework import serializers, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from apps.appointments.models import AppointmentStatus
from apps.clients.models import ClientProfile
from apps.permissions.permissions import IsAdminOrSuperAdmin, IsClient
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    client_name = serializers.CharField(source="client.user.full_name", read_only=True)
    lawyer_name = serializers.CharField(source="lawyer.user.full_name", read_only=True)

    class Meta:
        model = Review
        fields = [
            "id",
            "appointment",
            "client",
            "client_name",
            "lawyer",
            "lawyer_name",
            "rating",
            "title",
            "comment",
            "is_approved",
            "moderation_notes",
            "created_at",
        ]
        read_only_fields = ["client", "lawyer", "is_approved", "moderation_notes", "created_at"]

    def validate_appointment(self, appointment):
        request = self.context["request"]
        if appointment.client.user_id != request.user.id:
            raise serializers.ValidationError("You can only review your own appointments.")
        if appointment.status != AppointmentStatus.COMPLETED:
            raise serializers.ValidationError("Reviews are only allowed for completed appointments.")
        return appointment


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.select_related("client__user", "lawyer__user", "appointment").all()
    serializer_class = ReviewSerializer
    filterset_fields = ["lawyer", "rating", "is_approved"]

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [AllowAny()]
        if self.action in ("moderate",):
            return [IsAdminOrSuperAdmin()]
        return [IsClient()]

    def get_queryset(self):
        qs = super().get_queryset()
        if self.action == "list" and not (self.request.user and self.request.user.is_staff):
            return qs.filter(is_approved=True)
        return qs

    def perform_create(self, serializer):
        apt = serializer.validated_data["appointment"]
        client, _ = ClientProfile.objects.get_or_create(user=self.request.user)
        serializer.save(client=client, lawyer=apt.lawyer)

    @action(detail=True, methods=["post"], permission_classes=[IsAdminOrSuperAdmin], url_path="moderate")
    def moderate(self, request, pk=None):
        review = self.get_object()
        review.is_approved = bool(request.data.get("is_approved", True))
        review.moderation_notes = request.data.get("moderation_notes", "")
        review.save()
        return Response(ReviewSerializer(review).data)
