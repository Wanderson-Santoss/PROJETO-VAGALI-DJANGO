# projeto_vagali/vagali/views.py
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticated, BasePermission, SAFE_METHODS 
from django.contrib.auth.models import User
from .serializers import RegistroSerializer, DemandaSerializer 
from .models import Perfil, Demanda # Perfil e Demanda já estão aqui, ótimo.


# ===============================================
# 1. VIEW PARA AUTENTICAÇÃO (REGISTRO)
# ===============================================
class RegistroView(generics.CreateAPIView):
    """
    Endpoint para Cadastro de novos Usuários.
    """
    queryset = User.objects.all()
    serializer_class = RegistroSerializer


# ===============================================
# PERMISSÃO CUSTOMIZADA: Restringe a criação de Demanda a Clientes
# ===============================================
class IsCliente(BasePermission):
    """
    Permite acesso de leitura (GET) a todos, mas restringe a criação (POST, PUT, DELETE) 
    apenas a usuários autenticados que são Clientes (is_cliente=True).
    """
    def has_permission(self, request, view):
        # Permite requisições de leitura (GET, HEAD, OPTIONS) para todos
        if request.method in SAFE_METHODS:
            return True
        
        # Para requisições de escrita (POST, PUT, DELETE), exige autenticação
        if not request.user.is_authenticated:
            return False
            
        # Verifica se o usuário autenticado é um cliente
        # Usa hasattr para garantir que o 'perfil' existe antes de acessar
        return hasattr(request.user, 'perfil') and request.user.perfil.is_cliente


# ===============================================
# 2. VIEWSET PARA DEMANDAS (CRUD)
# ===============================================
class DemandaViewSet(viewsets.ModelViewSet):
    """
    Endpoint para gerenciar Demandas. 
    A criação é restrita a clientes logados.
    """
    queryset = Demanda.objects.all()
    serializer_class = DemandaSerializer
    
    # Aplica as permissões: Deve estar logado E ser Cliente
    permission_classes = [IsAuthenticated, IsCliente] 
    
    def perform_create(self, serializer):
        # O DRF chama este método antes de salvar.
        # Ele injeta o cliente logado na demanda antes de salvá-la no banco.
        serializer.save(cliente=self.request.user)
            
    # Opcional: Define a ordem de listagem (mais recente primeiro)
    def get_queryset(self):
        return Demanda.objects.all().order_by('-data_criacao')