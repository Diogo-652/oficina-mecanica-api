from django.db import models
from clientes.models import Veiculo

class Mecanico(models.Model):
    nome = models.CharField(max_length=200)
    especialidade = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)

    class Meta:
        db_table = 'mecanicos'
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome} - {self.especialidade}"


class OrdemDeServico(models.Model):
    STATUS_CHOICES = [
        ('aberta', 'Aberta'),
        ('em_andamento', 'Em Andamento'),
        ('aguardando_peca', 'Aguardando Peça'),
        ('concluida', 'Concluída'),
        ('cancelada', 'Cancelada'),
    ]

    veiculo = models.ForeignKey(Veiculo, on_delete=models.PROTECT, related_name='ordens')
    mecanico = models.ForeignKey(Mecanico, on_delete=models.PROTECT, related_name='ordens')
    descricao = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='aberta')
    valor_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    data_entrada = models.DateTimeField(auto_now_add=True)
    data_saida = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = 'ordens_de_servico'
        ordering = ['-data_entrada']

    def __str__(self):
        return f"OS #{self.id} - {self.veiculo.placa} ({self.status})"


class ItemOS(models.Model):
    ordem = models.ForeignKey(OrdemDeServico, on_delete=models.CASCADE, related_name='itens')
    descricao = models.CharField(max_length=200)
    quantidade = models.IntegerField(default=1)
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'itens_os'

    @property
    def subtotal(self):
        return self.quantidade * self.preco_unitario

    def __str__(self):
        return f"{self.descricao} x{self.quantidade}"
