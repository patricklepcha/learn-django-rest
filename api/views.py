from rest_framework import permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def signup(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if username and password:
        if User.objects.filter(username=username).exists():
            return Response({"Error":"Username Already Exist"})
        user = User.objects.create_user(username=username,password=password)

        usernames = [u.username for u in User.objects.all()]

        return Response(usernames)

    return Response({"Error":"Provide the credentials"})


@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def signin(request):

    username = request.data.get('username')
    password = request.data.get('password')

    if username and password:
        user = authenticate(username=username,password=password)

        if user is not None:
            token, created = Token.objects.get_or_create(user=user)

            return Response({"Token":token.key})
        else:
            return Response({"Error":"Invalid Credentials"})

    return Response({"Error":"Provide the credentials"})

@api_view(["GET"])
def all_users(request):
    usernames = [user.username for user in User.objects.all()]
    return Response(usernames)