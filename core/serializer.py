from rest_framework import serializers
from .models import Estudiante, Grupo

# Serializador para los Grupos
class GrupoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grupo
        fields = '__all__'

# Serializador para los Estudiantes
class EstudianteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estudiante
        fields = '__all__'