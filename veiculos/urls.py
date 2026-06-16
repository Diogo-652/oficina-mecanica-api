from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_veiculos),          # GET (listar) e POST (cadastrar)
    path('<int:pk>/', views.detalhe_veiculo),    # GET, PUT, DELETE por ID
]
