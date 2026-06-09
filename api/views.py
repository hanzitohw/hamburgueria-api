from rest_framework import viewsets
from .models import Cliente, Hamburguer, Pedido
from .serializers import (
    ClienteSerializer,
    HamburguerSerializer,
    PedidoSerializer
)

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

class HamburguerViewSet(viewsets.ModelViewSet):
    queryset = Hamburguer.objects.all()
    serializer_class = HamburguerSerializer

class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.all()
    serializer_class = PedidoSerializer