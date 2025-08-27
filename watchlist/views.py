from rest_framework import viewsets, permissions, mixins, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import WatchlistItem
from .serializers import WatchlistItemSerializer
from .permissions import IsOwner

class WatchlistViewSet(viewsets.GenericViewSet,
                       mixins.ListModelMixin,
                       mixins.CreateModelMixin,
                       mixins.DestroyModelMixin):
    """
    list: GET /api/watchlist/  -> list user's watchlist
    create: POST /api/watchlist/ -> add item (body: {"content_id": <id>})
    destroy: DELETE /api/watchlist/{pk}/ -> remove item
    """
    serializer_class = WatchlistItemSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return WatchlistItem.objects.filter(user=self.request.user).select_related('content')

    def perform_create(self, serializer):
        serializer.save()

    @action(detail=False, methods=['delete'], url_path='remove-by-content/(?P<content_id>[^/.]+)')
    def remove_by_content(self, request, content_id=None):
        qs = WatchlistItem.objects.filter(user=request.user, content_id=content_id)
        deleted = qs.delete()
        return Response({'deleted': bool(deleted[0])}, status=status.HTTP_200_OK)
