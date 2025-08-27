from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Review
from contents.models import Content
from django.db.models import Avg, Count

@receiver(post_save, sender=Review)
@receiver(post_delete, sender=Review)
def update_content_rating(sender, instance, **kwargs):
    content = instance.content
    stats = content.reviews.aggregate(avg=Avg('rating'), count=Count('id'))
    avg = stats['avg'] or 0
    count = stats['count'] or 0
