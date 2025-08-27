from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'content', 'rating', 'created_at')
    search_fields = ('user__email', 'content__title', 'comment')
    list_filter = ('rating', 'created_at')
