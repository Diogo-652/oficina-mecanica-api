from rest_framework import serializers
from .models import Mecanico, OrdemDeServico, ItemOS

class MecanicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mecanico
        fields = '__all__'

class ItemOSSerializer(serializers.ModelSerializer):
    subtotal = serializers.ReadOnlyField()

    class Meta:
        model = ItemOS
        fields = '__all__'

class OrdemDeServicoSerializer(serializers.ModelSerializer):
    itens = ItemOSSerializer(many=True, read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    veiculo_placa = serializers.CharField(source='veiculo.placa', read_only=True)
    mecanico_nome = serializers.CharField(source='mecanico.nome', read_only=True)

    class Meta:
        model = OrdemDeServico
        fields = '__all__'

class OrdemDeServicoListSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    veiculo_placa = serializers.CharField(source='veiculo.placa', read_only=True)
    mecanico_nome = serializers.CharField(source='mecanico.nome', read_only=True)

    class Meta:
        model = OrdemDeServico
        fields = ['id', 'veiculo_placa', 'mecanico_nome', 'status', 'status_display', 'valor_total', 'data_entrada']
