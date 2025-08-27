from django.urls import path
from .views import SubscriptionPlanListView, CreateCheckoutSessionView, SubscriptionStatusView
from . webhooks import *


urlpatterns = [
    path('plans/', SubscriptionPlanListView.as_view(), name='subscription-plans'),
    path('create-checkout-session/', CreateCheckoutSessionView.as_view(), name='create-checkout'),
    path('status/', SubscriptionStatusView.as_view(), name='subscription-status'),
    path('stripe/webhook/', stripe_webhook, name='stripe-webhook'),

]

