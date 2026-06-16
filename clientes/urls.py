from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClienteViewSet, VeiculoViewSet

router = DefaultRouter()
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'veiculos', VeiculoViewSet, basename='veiculo')

urlpatterns = [
    path('', include(router.urls)),
]
