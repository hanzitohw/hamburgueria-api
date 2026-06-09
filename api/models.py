from django.db import models

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)

    def __str__(self):
        return self.nome


class Hamburguer(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.nome


class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    hamburguer = models.ForeignKey(Hamburguer, on_delete=models.CASCADE)
    quantidade = models.IntegerField()
    status = models.CharField(max_length=30)

    def __str__(self):
        return f"Pedido {self.id}"
