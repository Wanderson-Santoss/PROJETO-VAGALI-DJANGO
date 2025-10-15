from django.db import models

# Create your models here.
from django.contrib.auth.models import User

# TUPLAS DE ESCOLHAS (Ajuda a manter a consistência dos dados)
CATEGORIAS_CHOICES = [
    ('ELETRICA', 'Elétrica e Manutenção'),
    ('HIDRAULICA', 'Hidráulica e Encanamento'),
    ('TI', 'Tecnologia e Informática'),
    ('AULAS', 'Aulas Particulares'),
    ('FRETE', 'Fretes e Entregas'),
    ('OUTROS', 'Outros Serviços'),
]


# =================================================================
# MODELO 1: Perfil do Usuário (Cliente ou Profissional)
# =================================================================

class Perfil(models.Model):
    # Relação Um-para-Um com o Usuário Padrão do Django
    # Ao deletar o User, o Perfil também é deletado (CASCADE)

    usuario = models.OneToOneField(User, on_delete=models.CASCADE);


    #Campos de cadastro
    cpf = models.CharField(max_length=14, unique=True, verbose_name="CPF")
    telefone = models.CharField(max_length=15, verbose_name="Número de Telefone")

    # Campo para determinar o papel de cliente ou profissional
    # Booleano que define o papel, o usuário pode ter ambos 'True' se quiser.
    is_cliente = models.BooleanField(default=True, verbose_name="É Cliente?")
    is_profissional = models.BooleanField(default=False, verbose_name="É Profissional?")


    # Futuros campos para Perfil Profissional (Descrição, Habilidades, etc.)

    def __str__(self):
        return self.usuario.username
    

    class Meta:
        verbose_name = "Perfil de Usuario"
        verbose_name_plural = "Perfis de Usuários"



# =================================================================
# MODELO 2: Demanda (Serviço a ser contratado)
# =================================================================

class Demanda(models.Model):
    #Quem criou a demanda (relacionamento com o usuário padrão)
    cliente = models.ForeignKey(
        User,
        on_delete = models.CASCADE,
        related_name = 'demandas_criadas',
        limit_choices_to = {'perfil__is_cliente': True} #Opcional: só cliente pode criar demanda
    )

    #Formulario das demandas
    titulo = models.CharField(max_length=100, verbose_name="Título do Serviço")
    subtitulo = models.CharField(max_length=200, verbose_name="Slogan/Subtítulo")

    categoria = models.CharField(
        max_length= 100, 
        choices=CATEGORIAS_CHOICES,
        default='OUTROS', verbose_name="Categoria"
    )
    
    descricao = models.TextField(verbose_name="Descrição Detalhada")


    #Campo opcional (blank=True e null=True)
    orcamento = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        blank=True, 
        null=True, 
        verbose_name="Orçamento Desejado (R$)"
    )

    localizacao = models.CharField(max_length= 150, verbose_name="Localização do Serviço")

    #Campos opcionais para por imagens ou videos (deixei URL por Enquanto pq nao sei como funciona)

    imagem_url = models.URLField(max_length=200, blank=True, null=True, verbose_name="URL da Imagem")
    video_url = models.URLField(max_length=200, blank=True, null=True, verbose_name="URL do Vídeo")


    data_criacao = models.DateTimeField(auto_now_add=True)  #Salva o arquivo com a hora exata do dispositivo
 
    def __str__(self):
        return self.titulo
    

    class Meta:
        verbose_name = "Demanda de Serviço"
        verbose_name_plural = "Demandas de Serviços"
        ordering = ['-data_criacao'] # Mais recente primeiro