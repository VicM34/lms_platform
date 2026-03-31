from rest_framework import viewsets
from .models import User
from .serializers import UserSerializer


class UserViewSet(viewsets.ModelViewSet):
    """
    ViewSet for User profile CRUD operations
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer