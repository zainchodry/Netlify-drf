from rest_framework import serializers
from .models import Review
from contents.serializers import ContentListSerializer
from django.db import IntegrityError



class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.SerializerMethodField(read_only=True)
    content_detail = ContentListSerializer(source='content', read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'user', 'content', 'content_detail', 'rating', 'comment', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'content_detail', 'created_at', 'updated_at']

    def get_user(self, obj):
        return {
            'id': obj.user.id,
            'username': getattr(obj.user, 'username', None),
            'email': getattr(obj.user, 'email', None),
            'profile_image': getattr(obj.user, 'profile_image', None) and obj.user.profile_image.url
        }

    def validate_rating(self, value):
        if not (1 <= value <= 5):
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value

    def create(self, validated_data):
        user = self.context['request'].user
        content = validated_data['content']
        # enforce one-review-per-user-per-content with friendly error
        if Review.objects.filter(user=user, content=content).exists():
            raise serializers.ValidationError("You have already reviewed this content.")
        return Review.objects.create(user=user, **validated_data)
