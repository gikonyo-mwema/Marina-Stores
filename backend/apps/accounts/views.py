"""
API views for Marina Stores accounts.
"""

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .permissions import IsSuperUser
from .serializers import (
    PasswordChangeSerializer,
    UserRegistrationSerializer,
)


class RegisterView(generics.CreateAPIView):
    """
    Register a new user account.
    Only authenticated superusers may create accounts.
    """

    serializer_class = UserRegistrationSerializer
    permission_classes = [IsSuperUser]


class CurrentUserView(APIView):
    """
    Return information about the currently authenticated user.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(
            {
                "id": str(request.user.id),
                "username": request.user.username,
                "email": request.user.email,
                "is_authenticated": request.user.is_authenticated,
            }
        )

class PasswordChangeView(generics.GenericAPIView):
    """
    Allow authenticated users to change their passwords.
    """

    serializer_class = PasswordChangeSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {"detail": "Password changed successfully."},
            status=200,
        )
