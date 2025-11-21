from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

@api_view(['POST'])
def signup(request):
    name = request.data.get("name")
    email = request.data.get("email")
    password = request.data.get("password")

    if User.objects.filter(username=email).exists():
        return Response({"error": "User already exists"})

    user = User.objects.create_user(username=email, email=email, password=password)
    user.first_name = name
    user.save()

    return Response({"success": True, "message": "User created"})

@api_view(['POST'])
def login_user(request):
    email = request.data.get("email")
    password = request.data.get("password")

    user = authenticate(username=email, password=password)

    if user is None:
        return Response({"error": "Invalid credentials"})

    return Response({
        "success": True,
        "name": user.first_name,
        "email": user.email,
    })