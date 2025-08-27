from django.db.models import F
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Category, Genre, Content, Episode
from .serializers import (
    CategorySerializer, GenreSerializer,
    ContentListSerializer, ContentDetailSerializer, ContentWriteSerializer,
    EpisodeSerializer, EpisodeWriteSerializer
)
from .permissions import IsStaffOrReadOnly, IsSubscribedOrFree
from rest_framework.permissions import IsAuthenticated


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by('name')
    serializer_class = CategorySerializer
    lookup_field = 'slug'
    search_fields = ['name']
    ordering_fields = ['name', 'created_at']

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsStaffOrReadOnly()]
        return [IsSubscribedOrFree()]


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all().order_by('name')
    serializer_class = GenreSerializer
    lookup_field = 'slug'
    search_fields = ['name']
    ordering_fields = ['name', 'created_at']

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsStaffOrReadOnly()]
        return [IsSubscribedOrFree()]


class ContentViewSet(viewsets.ModelViewSet):
    """
    GET list/detail: authenticated users can see metadata.
    POST/PUT/PATCH/DELETE: staff only (upload thumbnails/videos, manage items).
    """
    queryset = Content.objects.select_related('created_by').prefetch_related('categories', 'genres', 'episodes')
    lookup_field = 'slug'
    filterset_fields = {
        'type': ['exact'],
        'is_premium': ['exact'],
        'categories__slug': ['exact'],
        'genres__slug': ['exact'],
        'age_rating': ['exact'],
        'release_date': ['gte', 'lte'],
    }
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'release_date', 'views', 'title']

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsStaffOrReadOnly()]
        return [IsSubscribedOrFree()]

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ContentWriteSerializer
        if self.action == 'list':
            return ContentListSerializer
        return ContentDetailSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=['post'])
    def increment_view(self, request, slug=None):
        Content.objects.filter(slug=slug).update(views=F('views') + 1)
        return Response({'ok': True})

    @action(detail=True, methods=['get'])
    def stream(self, request, slug=None):
        content = self.get_object()

        if content.type == Content.SERIES:
            return Response(
                {'detail': 'Use /episodes/{id}/stream for series episodes.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not content.is_premium:
            if content.video_file:
                return Response({'stream_url': request.build_absolute_uri(content.video_file.url)})
            return Response({'detail': 'Video not available.'}, status=404)

        if not IsSubscribedOrFree.user_is_active_subscriber(request.user):
            return Response({'detail': 'Subscription required.'}, status=403)

        if content.video_file:
            return Response({'stream_url': request.build_absolute_uri(content.video_file.url)})
        return Response({'detail': 'Video not available.'}, status=404)


class EpisodeViewSet(viewsets.ModelViewSet):
    queryset = Episode.objects.select_related('content')
    lookup_field = 'pk'
    filterset_fields = {
        'content__slug': ['exact'],
        'season_number': ['exact', 'gte', 'lte'],
    }
    search_fields = ['title', 'description']
    ordering_fields = ['season_number', 'episode_number', 'created_at']

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsStaffOrReadOnly()]
        return [IsSubscribedOrFree()]

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return EpisodeWriteSerializer
        return EpisodeSerializer

    @action(detail=True, methods=['get'])
    def stream(self, request, pk=None):
        ep = self.get_object()

        if not ep.is_premium:
            if ep.video_file:
                return Response({'stream_url': request.build_absolute_uri(ep.video_file.url)})
            return Response({'detail': 'Video not available.'}, status=404)

        if not IsSubscribedOrFree.user_is_active_subscriber(request.user):
            return Response({'detail': 'Subscription required.'}, status=403)

        if ep.video_file:
            return Response({'stream_url': request.build_absolute_uri(ep.video_file.url)})
        return Response({'detail': 'Video not available.'}, status=404)
