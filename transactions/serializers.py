from rest_framework import serializers
from .models import Transacao

class TransacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transacao

        fields = [
            'id',
            'titulo',
            'descricao',
            'valor',
            'data',
            'user',
            'categoria',
            'criado_em',
        ]

        read_only_fields = [
            'id',
            'user',
            'criado_em'
        ]

    def validate_titulo(self, value):
        value = value.strip()

        if len(value) < 3:
            raise serializers.ValidationError(
                "O título deve ter pelo menos 3 caracteres."
            )

        return value

    def validate_valor(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "O valor deve ser maior que zero."
            )

        return value