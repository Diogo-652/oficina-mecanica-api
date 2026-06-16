from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Cliente, Veiculo
from .serializers import ClienteSerializer, VeiculoSerializer, ClienteSimplificadoSerializer

class ClienteViewSet(viewsets.ModelViewSet):
    """
    CRUD completo de Clientes
    - GET    /api/clientes/         -> lista todos
    - POST   /api/clientes/         -> cadastra novo
    - GET    /api/clientes/{id}/    -> busca por id
    - PUT    /api/clientes/{id}/    -> edita completo
    - PATCH  /api/clientes/{id}/    -> edita parcial
    - DELETE /api/clientes/{id}/    -> remove
    """
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

    def get_serializer_class(self):
        if self.action == 'list':
            return ClienteSimplificadoSerializer
        return ClienteSerializer

    @action(detail=True, methods=['get'])
    def veiculos(self, request, pk=None):
        """GET /api/clientes/{id}/veiculos/ -> veículos do cliente"""
        cliente = self.get_object()
        veiculos = cliente.veiculos.all()
        serializer = VeiculoSerializer(veiculos, many=True)
        return Response(serializer.data)


class VeiculoViewSet(viewsets.ModelViewSet):
    """
    CRUD completo de Veículos
    - GET    /api/veiculos/         -> lista todos
    - POST   /api/veiculos/         -> cadastra novo
    - GET    /api/veiculos/{id}/    -> busca por id
    - PUT    /api/veiculos/{id}/    -> edita completo
    - PATCH  /api/veiculos/{id}/    -> edita parcial
    - DELETE /api/veiculos/{id}/    -> remove
    """
    queryset = Veiculo.objects.all()
    serializer_class = VeiculoSerializer
