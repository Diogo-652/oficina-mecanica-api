from rest_framework import serializers
from .models import Cliente, Veiculo

class VeiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Veiculo
        fields = '__all__'

class ClienteSerializer(serializers.ModelSerializer):
    veiculos = VeiculoSerializer(many=True, read_only=True)

    class Meta:
        model = Cliente
        fields = '__all__'

class ClienteSimplificadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ['id', 'nome', 'cpf', 'telefone', 'email']
