from django.contrib import admin
from .models import Cliente, Veiculo

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cpf', 'telefone', 'email', 'created_at']
    search_fields = ['nome', 'cpf']

@admin.register(Veiculo)
class VeiculoAdmin(admin.ModelAdmin):
    list_display = ['placa', 'marca', 'modelo', 'ano', 'cor', 'cliente']
    search_fields = ['placa', 'marca', 'modelo']
