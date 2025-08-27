from django.contrib import admin
from .models import WatchlistItem



@admin.register(WatchlistItem)
class WatchlistItemAdmin(admin.ModelAdmin):
    list_display = ('user', 'content', 'added_at')
    search_fields = ('user__email', 'content__title')
    list_filter = ('added_at',)
