"""URL routes for lawyers app."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import LawyerProfileViewSet, LawyerSpecializationViewSet

router = DefaultRouter()
router.register("specializations", LawyerSpecializationViewSet, basename="lawyer-specializations")
router.register("", LawyerProfileViewSet, basename="lawyers")

urlpatterns = [
    path("", include(router.urls)),
]
