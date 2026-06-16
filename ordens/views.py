from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Mecanico, OrdemDeServico, ItemOS
from .serializers import (
    MecanicoSerializer,
    OrdemDeServicoSerializer,
    OrdemDeServicoListSerializer,
    ItemOSSerializer
)

class MecanicoViewSet(viewsets.ModelViewSet):
    """
    CRUD completo de Mecânicos
    - GET    /api/mecanicos/         -> lista todos
    - POST   /api/mecanicos/         -> cadastra novo
    - GET    /api/mecanicos/{id}/    -> busca por id
    - PUT    /api/mecanicos/{id}/    -> edita completo
    - PATCH  /api/mecanicos/{id}/    -> edita parcial
    - DELETE /api/mecanicos/{id}/    -> remove
    """
    queryset = Mecanico.objects.all()
    serializer_class = MecanicoSerializer


class OrdemDeServicoViewSet(viewsets.ModelViewSet):
    """
    CRUD completo de Ordens de Serviço
    - GET    /api/ordens/            -> lista todas
    - POST   /api/ordens/            -> abre nova OS
    - GET    /api/ordens/{id}/       -> busca por id
    - PUT    /api/ordens/{id}/       -> edita completo
    - PATCH  /api/ordens/{id}/       -> edita parcial (ex: atualizar status)
    - DELETE /api/ordens/{id}/       -> remove
    """
    queryset = OrdemDeServico.objects.all()

    def get_serializer_class(self):
        if self.action == 'list':
            return OrdemDeServicoListSerializer
        return OrdemDeServicoSerializer

    @action(detail=True, methods=['patch'])
    def status(self, request, pk=None):
        """PATCH /api/ordens/{id}/status/ -> atualiza só o status"""
        ordem = self.get_object()
        novo_status = request.data.get('status')
        if not novo_status:
            return Response({'erro': 'Campo status é obrigatório'}, status=status.HTTP_400_BAD_REQUEST)
        ordem.status = novo_status
        ordem.save()
        serializer = OrdemDeServicoSerializer(ordem)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def abertas(self, request):
        """GET /api/ordens/abertas/ -> lista só as OS abertas"""
        ordens = OrdemDeServico.objects.filter(status='aberta')
        serializer = OrdemDeServicoListSerializer(ordens, many=True)
        return Response(serializer.data)


class ItemOSViewSet(viewsets.ModelViewSet):
    """
    CRUD de Itens de uma Ordem de Serviço
    """
    queryset = ItemOS.objects.all()
    serializer_class = ItemOSSerializer
