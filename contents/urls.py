from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, GenreViewSet, ContentViewSet, EpisodeViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'genres', GenreViewSet, basename='genre')
router.register(r'items', ContentViewSet, basename='content')
router.register(r'episodes', EpisodeViewSet, basename='episode')

urlpatterns = [
    path('', include(router.urls)),
]
