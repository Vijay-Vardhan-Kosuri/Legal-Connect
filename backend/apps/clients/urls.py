"""URL routes for clients app."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import ClientProfileViewSet, LegalAssistantProfileViewSet, SupportTicketViewSet

router = DefaultRouter()
router.register("assistants", LegalAssistantProfileViewSet, basename="legal-assistants")
router.register("support-tickets", SupportTicketViewSet, basename="support-tickets")
router.register("", ClientProfileViewSet, basename="clients")

urlpatterns = [
    path("", include(router.urls)),
]
