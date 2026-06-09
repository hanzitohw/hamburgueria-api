from rest_framework import serializers
from .models import Cliente, Hamburguer, Pedido

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'

class HamburguerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hamburguer
        fields = '__all__'

class PedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pedido
        fields = '__all__'