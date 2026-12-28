from django.conf import settings
from django.db import models


class Perfil(models.Model):
    class Tipo(models.TextChoices):
        ADMIN = 'admin', 'Admin'
        USER = 'user', 'User'
        GESTOR = 'gestor', 'Gestor'

    utilizador = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='perfil',
    )
    tipo = models.CharField(
        max_length=10,
        choices=Tipo.choices,
        default=Tipo.USER,
    )

    class Meta:
        verbose_name = 'Perfil'
        verbose_name_plural = 'Perfis'

    def __str__(self):
        return f'{self.utilizador} ({self.get_tipo_display()})'