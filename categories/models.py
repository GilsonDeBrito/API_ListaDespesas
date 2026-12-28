from django.conf import settings
from django.db import models

# Create your models here.
class Categoria(models.Model):
    class Tipo(models.TextChoices):
        DESPESA = 'despesa', 'Despesa'
        RECEITA = 'receita', 'Receita'

    nome = models.CharField(max_length=100)
    tipo = models.CharField(max_length=100, choices=Tipo.choices)
    descricao = models.TextField(blank=True, null=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='categorias',
    )

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        
    def __str__(self):
        return self.nome