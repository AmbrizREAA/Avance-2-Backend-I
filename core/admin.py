from django.contrib import admin
from .models import Grupo, Estudiante, Materia, Profesor, Libro, Usuario

# Register your models here.

admin.site.register(Grupo)
admin.site.register(Estudiante)
admin.site.register(Profesor)
admin.site.register(Materia)
admin.site.register(Libro)
admin.site.register(Usuario)