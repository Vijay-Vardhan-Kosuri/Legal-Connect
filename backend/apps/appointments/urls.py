"""URL routes for appointments app."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import AppointmentViewSet, AvailabilitySlotViewSet

router = DefaultRouter()
router.register("availability", AvailabilitySlotViewSet, basename="availability-slots")
router.register("", AppointmentViewSet, basename="appointments")

urlpatterns = [
    path("", include(router.urls)),
]
