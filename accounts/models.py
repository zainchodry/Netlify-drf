from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(unique=True)
    profile_image = models.ImageField(upload_to='profiles', blank = True, null = True)
    is_subscribed = models.BooleanField(default=False)
    subscription_expiry = models.DateTimeField(blank = True, null = True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']