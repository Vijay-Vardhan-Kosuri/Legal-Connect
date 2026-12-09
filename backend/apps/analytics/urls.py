"""URL routes for analytics app."""
from django.urls import path
from .views import (
    AdminAnalyticsView,
    ClientAnalyticsView,
    FinanceAnalyticsView,
    LawyerAnalyticsView,
)

urlpatterns = [
    path("admin/", AdminAnalyticsView.as_view(), name="analytics-admin"),
    path("lawyer/", LawyerAnalyticsView.as_view(), name="analytics-lawyer"),
    path("client/", ClientAnalyticsView.as_view(), name="analytics-client"),
    path("finance/", FinanceAnalyticsView.as_view(), name="analytics-finance"),
]
