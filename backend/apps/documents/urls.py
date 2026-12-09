"""URL routes for documents app."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import CaseDocumentViewSet

router = DefaultRouter()
router.register("", CaseDocumentViewSet, basename="case-documents")

urlpatterns = [
    path("", include(router.urls)),
]
