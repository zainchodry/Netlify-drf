from rest_framework import serializers
from .models import WatchlistItem
from contents.serializers import ContentListSerializer
from contents.models import *

class WatchlistItemSerializer(serializers.ModelSerializer):
    content = ContentListSerializer(read_only=True)
    content_id = serializers.PrimaryKeyRelatedField(
        source='content', queryset=Content.objects.all(), write_only=True
    )

    class Meta:
        model = WatchlistItem
        fields = ['id', 'content', 'content_id', 'added_at']
        read_only_fields = ['id', 'content', 'added_at']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from contents.models import Content
        self.fields['content_id'].queryset = Content.objects.all()

    def create(self, validated_data):
        user = self.context['request'].user
        content = validated_data['content']
        # unique_together should handle duplicates, but we prefer friendly error
        obj, created = WatchlistItem.objects.get_or_create(user=user, content=content)
        if not created:
            raise serializers.ValidationError("This item is already in your watchlist.")
        return obj
