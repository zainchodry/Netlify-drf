from . models import *
from rest_framework import serializers



class RegisterSerializer(serializers.ModelSerializer):
    username = serializers.CharField(required = True)
    email = serializers.EmailField(required = True)
    password = serializers.CharField(write_only = True, required = True)
    confirm_password = serializers.CharField(write_only = True, required = True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'confirm_password']
        extra_kwargs = {
            'password':{'write_only':True},
            'confirm_password':{'write_only':True}
        }

    
    def validate_email(self, value):
        if User.objects.filter(email = value).exists():
            raise serializers.ValidationError("Email Already Exists")
        return value
    

    def validate(self, attrs):
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')

        if password != confirm_password:
            return serializers.ValidationError("Password Is Not Same")
        
        if len(password) < 8:
            return serializers.ValidationError("Password Must Be Greater than 8 digits")
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        user = User.objects.create_user(**validated_data)
        return user
    



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'profile_image', 'is_subscribed', 'subscription_expiry']
