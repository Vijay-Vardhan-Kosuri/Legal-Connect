"""Audit logging helper services."""
from .models import AuditLog


def get_client_ip(request):
    if not request:
        return None
    x_forwarded = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded:
        return x_forwarded.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR")


def log_audit_event(
    *,
    actor=None,
    action: str,
    resource_type: str,
    resource_id: str = "",
    details: dict | None = None,
    status_code: int = 200,
    request=None,
):
    """Record an audit log entry safely."""
    ip_address = get_client_ip(request)
    user_agent = request.META.get("HTTP_USER_AGENT", "")[:255] if request else ""
    return AuditLog.objects.create(
        actor=actor if (actor and getattr(actor, "is_authenticated", True)) else None,
        action=action,
        resource_type=resource_type,
        resource_id=str(resource_id or ""),
        ip_address=ip_address,
        user_agent=user_agent,
        details=details or {},
        status_code=status_code,
    )
