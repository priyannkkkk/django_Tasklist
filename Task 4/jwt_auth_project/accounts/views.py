from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import UserSerializer


# ---------------- SIGNUP VIEW ----------------
class SignupView(APIView):

    # GET (browser open)
    def get(self, request):
        return Response(
            {"message": "Signup Endpoint. Use POST to create a new account."},
            status=status.HTTP_200_OK
        )

    # POST (Signup)
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"success": True, "message": "User created successfully"},
                status=status.HTTP_201_CREATED
            )
        return Response(
            {"success": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )


# ---------------- LOGIN VIEW ----------------
class LoginView(APIView):

    # GET (browser open)
    def get(self, request):
        return Response(
            {"message": "Login Endpoint. Use POST to get JWT tokens."},
            status=status.HTTP_200_OK
        )

    # POST (login)
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)

        if user:
            refresh = RefreshToken.for_user(user)
            return Response(
                {
                    "success": True,
                    "access": str(refresh.access_token),
                    "refresh": str(refresh)
                },
                status=status.HTTP_200_OK
            )

        return Response(
            {"success": False, "error": "Invalid username or password"},
            status=status.HTTP_400_BAD_REQUEST
        )


# ---------------- PROTECTED VIEW ----------------
class ProtectedView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(
            {
                "message": "Authenticated request success!",
                "username": request.user.username,
                "email": request.user.email,
            },
            status=status.HTTP_200_OK
        )
