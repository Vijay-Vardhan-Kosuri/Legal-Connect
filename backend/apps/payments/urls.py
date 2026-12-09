"""URL routes for payments and refunds."""
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import PaymentViewSet, RefundViewSet

router = DefaultRouter()
router.register("refunds", RefundViewSet, basename="refunds")
router.register("", PaymentViewSet, basename="payments")

urlpatterns = [
    path("", include(router.urls)),
]
