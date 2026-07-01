from rest_framework import serializers
from . import models
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","email","username"]

class Profile(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = models.Profile
        fields = "__all__"