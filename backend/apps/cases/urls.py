"""URL routes for cases app."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import CaseCategoryViewSet, CaseViewSet

router = DefaultRouter()
router.register("categories", CaseCategoryViewSet, basename="case-categories")
router.register("", CaseViewSet, basename="cases")

urlpatterns = [
    path("", include(router.urls)),
]
