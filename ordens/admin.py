from django.contrib import admin
from .models import Mecanico, OrdemDeServico, ItemOS

@admin.register(Mecanico)
class MecanicoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'especialidade', 'telefone']
    search_fields = ['nome']

class ItemOSInline(admin.TabularInline):
    model = ItemOS
    extra = 1

@admin.register(OrdemDeServico)
class OrdemDeServicoAdmin(admin.ModelAdmin):
    list_display = ['id', 'veiculo', 'mecanico', 'status', 'valor_total', 'data_entrada']
    list_filter = ['status']
    search_fields = ['veiculo__placa']
    inlines = [ItemOSInline]
