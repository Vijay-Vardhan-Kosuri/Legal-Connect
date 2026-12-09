"""Review model linked to completed appointments."""
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Avg


class Review(models.Model):
    """Appointment-verified client review for a lawyer."""

    appointment = models.OneToOneField(
        "appointments.Appointment",
        on_delete=models.CASCADE,
        related_name="review",
    )
    client = models.ForeignKey(
        "clients.ClientProfile",
        on_delete=models.CASCADE,
        related_name="reviews",
    )
    lawyer = models.ForeignKey(
        "lawyers.LawyerProfile",
        on_delete=models.CASCADE,
        related_name="reviews",
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    title = models.CharField(max_length=150, blank=True, default="")
    comment = models.TextField()
    is_approved = models.BooleanField(default=True, db_index=True)
    moderation_notes = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.recalculate_lawyer_rating()

    def recalculate_lawyer_rating(self):
        agg = Review.objects.filter(lawyer=self.lawyer, is_approved=True).aggregate(
            avg=Avg("rating")
        )
        count = Review.objects.filter(lawyer=self.lawyer, is_approved=True).count()
        self.lawyer.average_rating = round(agg["avg"] or 0, 2)
        self.lawyer.total_reviews = count
        self.lawyer.save(update_fields=["average_rating", "total_reviews"])
