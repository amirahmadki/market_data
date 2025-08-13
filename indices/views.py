from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import EquityIndexMaster, EquityIndexMarket, BondIndexMaster, BondIndexMarket
from .serializers import (
    EquityIndexMasterSerializer, EquityIndexMarketSerializer,
    BondIndexMasterSerializer, BondIndexMarketSerializer
)
from django.contrib.auth.models import User
from .serializers import RegisterSerializer
from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import RefreshToken

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            "user": serializer.data,
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


class EquityIndexMasterViewSet(viewsets.ModelViewSet):
    queryset = EquityIndexMaster.objects.all()
    serializer_class = EquityIndexMasterSerializer

class EquityIndexMarketViewSet(viewsets.ModelViewSet):
    queryset = EquityIndexMarket.objects.all()
    serializer_class = EquityIndexMarketSerializer

class BondIndexMasterViewSet(viewsets.ModelViewSet):
    queryset = BondIndexMaster.objects.all()
    serializer_class = BondIndexMasterSerializer

class BondIndexMarketViewSet(viewsets.ModelViewSet):
    queryset = BondIndexMarket.objects.all()
    serializer_class = BondIndexMarketSerializer
