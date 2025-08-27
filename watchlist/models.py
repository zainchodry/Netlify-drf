from django.db import models
from django.conf import settings
from contents.models import Content

class WatchlistItem(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='watchlist_items'
    )
    content = models.ForeignKey(
        Content,
        on_delete=models.CASCADE,
        related_name='watchlisted_by'
    )
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'content')
        ordering = ['-added_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['content']),
        ]

    def __str__(self):
        return f"{self.user.email} -> {self.content.title}"
