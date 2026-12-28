from rest_framework import serializers
from .models import Perfil

class PerfilSerializer(serializers.ModelSerializer):
    class Meta:
        model = Perfil
        
        fields = [
            'id', 
            'utilizador', 
            'tipo'
        ]

        read_only_fields = [
            'id', 
            'utilizador', 
            'tipo'
        ]