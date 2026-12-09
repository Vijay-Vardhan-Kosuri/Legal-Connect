"""ASGI config for LegalConnect with Channels WebSocket routing."""
import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

django_asgi_app = get_asgi_application()

from apps.notifications.routing import websocket_urlpatterns as notif_ws  # noqa: E402
from apps.messaging.routing import websocket_urlpatterns as msg_ws  # noqa: E402

application = ProtocolTypeRouter(
    {
        "http": django_asgi_app,
        "websocket": AuthMiddlewareStack(
            URLRouter(notif_ws + msg_ws)
        ),
    }
)
