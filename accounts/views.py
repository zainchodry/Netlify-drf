from django.shortcuts import render
from rest_framework import generics, permissions
from . models import *
from . serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response



class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]



class UserView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]



class UserGetView(APIView):
    def get(self, request):
        serializers = UserSerializer(user = request.user)
        return Response(serializers.data)
    
    