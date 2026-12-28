from django.conf import settings
from django.db import models

# Create your models here.

class Transacao(models.Model):

    titulo = models.CharField(max_length=100)

    descricao = models.TextField(blank=True, null=True)

    valor = models.DecimalField(max_digits=10, decimal_places=2)

    data = models.DateField()

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='transacoes'
    )

    categoria = models.ForeignKey(
        'categories.Categoria',
        on_delete=models.PROTECT,
        related_name='transacoes'
    )

    criado_em = models.DateTimeField(auto_now_add=True)


    class Meta:
        verbose_name = 'Transação'
        verbose_name_plural = 'Transações'

        
    def __str__(self):
        return self.titulo