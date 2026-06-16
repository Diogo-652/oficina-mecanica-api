from django.db import models
from clientes.models import Cliente


class Veiculo(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='veiculos')
    placa = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    ano = models.IntegerField()
    cor = models.CharField(max_length=30)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'veiculos'
        ordering = ['placa']

    def __str__(self):
        return f'{self.placa} - {self.marca} {self.modelo} ({self.ano})'
