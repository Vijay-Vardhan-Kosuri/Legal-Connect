"""Root URL configuration for LegalConnect API."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path


def health_check(request):
    """Health check endpoint for monitoring and CI verification."""
    return JsonResponse({"status": "healthy", "service": "LegalConnect API", "version": "1.0.0"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health_check, name="health-check"),
    path("api/v1/auth/", include("apps.accounts.urls")),
    path("api/v1/rbac/", include("apps.permissions.urls")),
    path("api/v1/lawyers/", include("apps.lawyers.urls")),
    path("api/v1/clients/", include("apps.clients.urls")),
    path("api/v1/appointments/", include("apps.appointments.urls")),
    path("api/v1/cases/", include("apps.cases.urls")),
    path("api/v1/documents/", include("apps.documents.urls")),
    path("api/v1/hearings/", include("apps.hearings.urls")),
    path("api/v1/messaging/", include("apps.messaging.urls")),
    path("api/v1/payments/", include("apps.payments.urls")),
    path("api/v1/invoices/", include("apps.invoicing.urls")),
    path("api/v1/notifications/", include("apps.notifications.urls")),
    path("api/v1/reviews/", include("apps.reviews.urls")),
    path("api/v1/analytics/", include("apps.analytics.urls")),
    path("api/v1/audit/", include("apps.audit.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
