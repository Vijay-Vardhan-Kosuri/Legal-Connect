"""Celery background tasks for email and reminder notifications."""
from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail
from .models import Notification, NotificationType


@shared_task
def send_notification_email_task(recipient_email: str, subject: str, body: str):
    """Send an email notification via configured SMTP backend."""
    send_mail(
        subject=subject,
        message=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[recipient_email],
        fail_silently=True,
    )


def create_notification(
    *,
    recipient,
    title: str,
    message: str,
    notification_type: str = NotificationType.SYSTEM,
    action_url: str = "",
    send_email: bool = False,
):
    notif = Notification.objects.create(
        recipient=recipient,
        title=title,
        message=message,
        notification_type=notification_type,
        action_url=action_url,
    )
    if send_email and recipient.email:
        send_notification_email_task.delay(recipient.email, title, message)
    return notif
