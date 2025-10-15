# projeto_vagali/vagali/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter # <--- Importe o Router
from rest_framework.authtoken.views import obtain_auth_token
from .views import RegistroView, DemandaViewSet # Importe o ViewSet

# 1. Cria o Router e registra o ViewSet
router = DefaultRouter()
# Cria as rotas: /api/demandas/ (POST, GET) e /api/demandas/ID/ (PUT, DELETE)
router.register(r'demandas', DemandaViewSet, basename='demandas') # Adicionado basename para segurança

# 2. Define os padrões de URL
urlpatterns = [
    # Autenticação (Rotas Manuais)
    path('registro/', RegistroView.as_view(), name='registro'),
    path('login/', obtain_auth_token, name='login'), 

    # API Principal (Rotas Automáticas do Router)
    # Como o projeto principal já tem 'api/', esta rota será '/api/demandas/'
    path('', include(router.urls)), 
]