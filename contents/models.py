from django.db import models
from django.conf import settings
from django.utils.text import slugify

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(TimeStampedModel):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        return super().save(*args, **kwargs)


class Genre(TimeStampedModel):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        return super().save(*args, **kwargs)


class Content(TimeStampedModel):
    MOVIE = 'MOVIE'
    SERIES = 'SERIES'
    TYPE_CHOICES = [(MOVIE, 'Movie'), (SERIES, 'Series')]

    AGE_RATINGS = [
        ('G', 'G'), ('PG', 'PG'), ('PG-13', 'PG-13'), ('R', 'R'), ('NC-17', 'NC-17'),
    ]

    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=280, unique=True, blank=True)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES, default=MOVIE)
    description = models.TextField(blank=True)
    release_date = models.DateField(blank=True, null=True)
    duration_minutes = models.PositiveIntegerField(blank=True, null=True)  # movies
    thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True)
    # For local dev you can use FileField. In prod, switch to S3 via django-storages.
    video_file = models.FileField(upload_to='videos/', blank=True, null=True)  # movies only
    is_premium = models.BooleanField(default=True)  # true => requires subscription
    age_rating = models.CharField(max_length=10, choices=AGE_RATINGS, blank=True, null=True)
    categories = models.ManyToManyField(Category, blank=True, related_name='contents')
    genres = models.ManyToManyField(Genre, blank=True, related_name='contents')
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, blank=True, null=True, related_name='created_contents'
    )
    views = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['type']),
            models.Index(fields=['slug']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)
            slug = base
            i = 1
            while Content.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                i += 1
                slug = f"{base}-{i}"
            self.slug = slug
        return super().save(*args, **kwargs)


class Episode(TimeStampedModel):
    """Only for type = SERIES contents. Each episode has its own video file."""
    content = models.ForeignKey(Content, on_delete=models.CASCADE, related_name='episodes')
    season_number = models.PositiveIntegerField(default=1)
    episode_number = models.PositiveIntegerField(default=1)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    duration_minutes = models.PositiveIntegerField(blank=True, null=True)
    video_file = models.FileField(upload_to='episodes/', blank=True, null=True)
    is_premium = models.BooleanField(default=True)

    class Meta:
        unique_together = ('content', 'season_number', 'episode_number')
        ordering = ['season_number', 'episode_number']
        indexes = [
            models.Index(fields=['content', 'season_number', 'episode_number']),
        ]

    def __str__(self):
        return f"S{self.season_number:02}E{self.episode_number:02} - {self.title}"
