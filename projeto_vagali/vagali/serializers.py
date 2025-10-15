from rest_framework import serializers

from django.contrib.auth.models import User

from .models import Perfil, Demanda   #Importei o modelo de Perfil



# Serializer para o Cadastro de Usuários (Registro)
class RegistroSerializer(serializers.ModelSerializer):
    #Campos personalizados que o perfil precisa

    cpf = serializers.CharField(max_length=14, write_only = True)
    telefone = serializers.CharField(max_length=15, write_only = True)

    password = serializers.CharField(write_only = True)

    class Meta:
        model = User
        # Campos que o usuário deve enviar: campos do User + campos do Perfil
        fields = ('username', 'email', 'password', 'cpf', 'telefone')
        # Garante que o email é obrigatório
        extra_kwargs = {'email': {'required': True}}

    def create(self, validated_data):
        # 1. Extrai os dados personalizados para o Perfil
        # O .pop() remove as chaves do dicionário de dados validados
        cpf = validated_data.pop('cpf')
        telefone = validated_data.pop('telefone')


            # 2. Cria o Usuário padrão do Django (salvando a senha criptografada)
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )


        # 3. Cria o Perfil relacionado a esse Usuário
        Perfil.objects.create(
            usuario=user,
            cpf=cpf,
            telefone=telefone,
            is_cliente=True,        # <-- Define como Cliente por padrão
            is_profissional=False   # <-- Define como Profissional por padrão (pode ser alterado)
        )

        return user
        

# ===============================================
# Futuro Serializer para o Modelo Demanda
# ===============================================
class DemandaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Demanda
        fields = '__all__' # Inclui todos os campos do modelo Demanda
        # fields = ['id', 'titulo', 'subtitulo', 'categoria', 'cliente', ...]