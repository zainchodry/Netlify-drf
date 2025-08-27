from rest_framework import serializers
from .models import Category, Genre, Content, Episode
from .permissions import IsSubscribedOrFree

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']



class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name', 'slug']



class EpisodeSerializer(serializers.ModelSerializer):
    # Hide video file path if user not subscribed and episode is premium
    stream_url = serializers.SerializerMethodField()

    class Meta:
        model = Episode
        fields = [
            'id', 'season_number', 'episode_number', 'title', 'description',
            'duration_minutes', 'is_premium', 'stream_url'
        ]

    def get_stream_url(self, obj: Episode):
        request = self.context.get('request')
        if not request or not request.user.is_authenticated:
            return None
        # Free if not premium
        if not obj.is_premium:
            return request.build_absolute_uri(obj.video_file.url) if obj.video_file else None
        # Require subscription
        if IsSubscribedOrFree.user_is_active_subscriber(request.user):
            return request.build_absolute_uri(obj.video_file.url) if obj.video_file else None
        return None



class ContentListSerializer(serializers.ModelSerializer):
    categories = CategorySerializer(many=True, read_only=True)
    genres = GenreSerializer(many=True, read_only=True)
    poster = serializers.ImageField(source='thumbnail', read_only=True)

    class Meta:
        model = Content
        fields = [
            'id', 'title', 'slug', 'type', 'description', 'release_date',
            'duration_minutes', 'poster', 'is_premium', 'age_rating', 'views',
            'categories', 'genres', 'created_at'
        ]



class ContentDetailSerializer(serializers.ModelSerializer):
    categories = CategorySerializer(many=True, read_only=True)
    genres = GenreSerializer(many=True, read_only=True)
    poster = serializers.ImageField(source='thumbnail', read_only=True)
    # For movies only; conditionally show based on subscription
    stream_url = serializers.SerializerMethodField()
    # For series
    episodes = EpisodeSerializer(many=True, read_only=True)

    class Meta:
        model = Content
        fields = [
            'id', 'title', 'slug', 'type', 'description', 'release_date',
            'duration_minutes', 'poster', 'is_premium', 'age_rating', 'views',
            'categories', 'genres', 'episodes', 'stream_url', 'created_at'
        ]

    def get_stream_url(self, obj: Content):
        # Only for MOVIE type
        if obj.type != Content.MOVIE:
            return None
        request = self.context.get('request')
        if not request or not request.user.is_authenticated:
            return None
        # Free if not premium
        if not obj.is_premium:
            return request.build_absolute_uri(obj.video_file.url) if obj.video_file else None
        # Require subscription
        if IsSubscribedOrFree.user_is_active_subscriber(request.user):
            return request.build_absolute_uri(obj.video_file.url) if obj.video_file else None
        return None



class ContentWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = [
            'title', 'type', 'description', 'release_date', 'duration_minutes',
            'thumbnail', 'video_file', 'is_premium', 'age_rating', 'categories', 'genres'
        ]



class EpisodeWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Episode
        fields = [
            'content', 'season_number', 'episode_number', 'title',
            'description', 'duration_minutes', 'video_file', 'is_premium'
        ]
