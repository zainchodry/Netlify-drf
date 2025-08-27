from django.contrib import admin
from .models import Category, Genre, Content, Episode

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)

class EpisodeInline(admin.TabularInline):
    model = Episode
    extra = 0

@admin.register(Content)
class ContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'type', 'is_premium', 'views', 'created_at')
    list_filter = ('type', 'is_premium', 'genres', 'categories')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [EpisodeInline]

@admin.register(Episode)
class EpisodeAdmin(admin.ModelAdmin):
    list_display = ('content', 'season_number', 'episode_number', 'title', 'is_premium')
    list_filter = ('season_number', 'is_premium')
    search_fields = ('title', 'content__title')
