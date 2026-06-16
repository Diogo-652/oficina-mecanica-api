from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MecanicoViewSet, OrdemDeServicoViewSet, ItemOSViewSet

router = DefaultRouter()
router.register(r'mecanicos', MecanicoViewSet, basename='mecanico')
router.register(r'ordens', OrdemDeServicoViewSet, basename='ordem')
router.register(r'itens', ItemOSViewSet, basename='item')

urlpatterns = [
    path('', include(router.urls)),
]
