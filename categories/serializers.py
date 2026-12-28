from rest_framework import serializers
from .models import Categoria


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = [
            'id',
            'nome',
            'tipo',
            'descricao',
            'user'
        ]
        read_only_fields = [
            'id',
            'user'
        ]

    def validate_name(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "O nome da categoria deve ter pelo menos 3 caracteres."
            )
        return value