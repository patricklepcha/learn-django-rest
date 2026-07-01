from rest_framework.decorators import api_view
from rest_framework.response import Response
from . import serializers, models
from django.contrib.auth.models import User

@api_view(["GET", "POST"])
def profile(request):
    serializer = serializers.Profile(request.user.profile)
    return Response(serializer.data)