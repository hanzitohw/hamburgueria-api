from rest_framework.routers import DefaultRouter
from .views import (
    ClienteViewSet,
    HamburguerViewSet,
    PedidoViewSet
)

router = DefaultRouter()

router.register('clientes', ClienteViewSet)
router.register('hamburgueres', HamburguerViewSet)
router.register('pedidos', PedidoViewSet)

urlpatterns = router.urls