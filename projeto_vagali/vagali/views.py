# projeto_vagali/vagali/views.py
from rest_framework import generics, viewsets
from django.contrib.auth.models import User
from .serializers import RegistroSerializer
from .models import Demanda
from .serializers import DemandaSerializer # <-- Vamos criar este Serializer logo


# ===============================================
# 1. VIEW PARA AUTENTICAÇÃO (REGISTRO)
#    - Usa generics.CreateAPIView para lidar com o POST de criação.
# ===============================================

class RegistroView(generics.CreateAPIView):
    """
    Endpoint para Cadastro de novos Usuários.
    Espera: username, email, password, cpf, telefone.
    """
    queryset = User.objects.all()
    serializer_class = RegistroSerializer


# ===============================================
# 2. VIEWSET PARA DEMANDAS (CRUD)
#    - Usa ModelViewSet para ter todas as operações CRUD em uma só classe.
# ===============================================

class DemandaViewSet(viewsets.ModelViewSet):
    """
    Endpoint para gerenciar Demandas (POST, GET, PUT, DELETE).
    """
    queryset = Demanda.objects.all()
    # Adicionaremos o serializer_class aqui depois de criá-lo.
    # serializer_class = DemandaSerializer 
    pass # Remova o 'pass' assim que criar o DemandaSerializer