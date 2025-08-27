from rest_framework.permissions import BasePermission, SAFE_METHODS
from django.utils import timezone




class IsStaffOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)



class IsSubscribedOrFree(BasePermission):
    """
    Read is allowed to all authenticated users (list/detail metadata).
    But streaming of premium content (video links) requires active subscription.
    We’ll enforce in views/actions and also conditionally expose fields in serializers.
    """
    def has_permission(self, request, view):
        # For listing/reading metadata, allow authenticated users
        if request.method in SAFE_METHODS:
            return bool(request.user and request.user.is_authenticated)
        return bool(request.user and request.user.is_authenticated)

    @staticmethod
    def user_is_active_subscriber(user):
        if not user or not user.is_authenticated:
            return False
        # fields set by subscriptions webhook earlier
        if getattr(user, 'is_subscribed', False) and getattr(user, 'subscription_expiry', None):
            return user.subscription_expiry >= timezone.now()
        return False
