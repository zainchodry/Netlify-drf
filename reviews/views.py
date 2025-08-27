from rest_framework import viewsets, permissions, mixins, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Review
from .serializers import ReviewSerializer
from .permissions import IsAuthorOrReadOnly
from django.db.models import Avg, Count

class ReviewViewSet(viewsets.ModelViewSet):
    """
    list: GET /api/reviews/ -> list all reviews (can filter by ?content=<id>)
    retrieve: GET /api/reviews/{pk}/
    create: POST /api/reviews/  -> payload: {"content": <id>, "rating": <1-5>, "comment": "..."}
    update/partial_update/destroy: author only
    """
    queryset = Review.objects.select_related('user', 'content').all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['comment', 'user__username', 'user__email']

    def get_queryset(self):
        qs = super().get_queryset()
        content_id = self.request.query_params.get('content')
        user_id = self.request.query_params.get('user')
        if content_id:
            qs = qs.filter(content_id=content_id)
        if user_id:
            qs = qs.filter(user_id=user_id)
        return qs

    @action(detail=False, methods=['get'], url_path='stats')
    def stats(self, request):
        """
        GET /api/reviews/stats/?content=<id>
        Returns avg rating and count for a content (or globally if no content provided)
        """
        content_id = request.query_params.get('content')
        qs = self.get_queryset()
        if content_id:
            qs = qs.filter(content_id=content_id)
        agg = qs.aggregate(avg_rating=Avg('rating'), count=Count('id'))
        return Response(agg)
