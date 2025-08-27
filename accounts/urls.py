from django.urls import path
from . views import *
from rest_framework_simplejwt.views import TokenRefreshView,TokenObtainPairView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('register', RegisterView.as_view(), name = 'register'),
    path('login', TokenObtainPairView.as_view(), name = 'login'),
    path('refresh', TokenRefreshView.as_view(), name = 'refresh'),
    path('users', UserView.as_view(), name = 'users'),
    path('me', UserGetView.as_view(), name = 'userget')
]
