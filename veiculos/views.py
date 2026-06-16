from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Veiculo
from .serializers import VeiculoSerializer


@api_view(['GET', 'POST'])
def lista_veiculos(request):
    """
    GET  - Lista todos os veículos
    POST - Cadastra um novo veículo
    """
    if request.method == 'GET':
        veiculos = Veiculo.objects.select_related('cliente').all()
        serializer = VeiculoSerializer(veiculos, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == 'POST':
        serializer = VeiculoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def detalhe_veiculo(request, pk):
    """
    GET    - Busca um veículo pelo ID
    PUT    - Edita um veículo
    DELETE - Exclui um veículo
    """
    try:
        veiculo = Veiculo.objects.select_related('cliente').get(pk=pk)
    except Veiculo.DoesNotExist:
        return Response({'erro': 'Veículo não encontrado.'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = VeiculoSerializer(veiculo)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == 'PUT':
        serializer = VeiculoSerializer(veiculo, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        veiculo.delete()
        return Response({'mensagem': 'Veículo excluído com sucesso.'}, status=status.HTTP_204_NO_CONTENT)
