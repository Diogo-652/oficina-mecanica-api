from rest_framework import serializers
from .models import Veiculo


class VeiculoSerializer(serializers.ModelSerializer):
    cliente_nome = serializers.CharField(source='cliente.nome', read_only=True)

    class Meta:
        model = Veiculo
        fields = ['id', 'cliente', 'cliente_nome', 'placa', 'marca', 'modelo', 'ano', 'cor', 'created_at']
        read_only_fields = ['id', 'cliente_nome', 'created_at']

    def validate_ano(self, value):
        if value < 1900 or value > 2030:
            raise serializers.ValidationError('Ano inválido.')
        return value

    def validate_placa(self, value):
        return value.upper()
