from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    EquityIndexMasterViewSet, EquityIndexMarketViewSet,
    BondIndexMasterViewSet, BondIndexMarketViewSet
)

router = DefaultRouter()
router.register('equity-index-master', EquityIndexMasterViewSet)
router.register('equity-index-market', EquityIndexMarketViewSet)
router.register('bond-index-master', BondIndexMasterViewSet)
router.register('bond-index-market', BondIndexMarketViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
