from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from datetime import datetime
from .models import Estudiante, Grupo, Profesor, Materia, Libro #importacioon obligatoria de MODELOS
from .serializer import EstudianteSerializer, GrupoSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

# Create your views here.

def index(request):
    # Conservamos la vista raíz original para mantener la estabilidad del servidor
    return render(request, 'index.html')

@login_required
def lista_alumnos(request):
    # Consulta general de todos los registros en la tabla
    todos_los_estudiantes = Estudiante.objects.all()
    
    # Consulta avanzada con filtro condicional
    estudiantes_activos = Estudiante.objects.filter(activo=True)
    
    # Empaquetado del diccionario de contexto que se inyectará en la plantilla
    contexto = {
        'todos': todos_los_estudiantes,
        'activos': estudiantes_activos
    }
    return render(request, 'alumnos.html', contexto)

def lista_materias(request):
    # Traemos todas las materias de la base de datos
    todas_las_materias = Materia.objects.all()
    
    # Armamos el contexto para la plantilla
    contexto = {
        'materias': todas_las_materias
    }
    return render(request, 'materias.html', contexto)

def login_view(request):
    # Vista personalizada de inicio de sesión (basada en función)
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/alumnos/')
        else:
            return render(request, 'login.html', {'error': 'Usuario o contraseña incorrectos'})
    return render(request, 'login.html')

def logout_view(request):
    # Cerramos la sesión y regresamos al login
    logout(request)
    return redirect('/login/')

@login_required
def lista_libros(request):
    # Traemos todos los libros de la base de datos
    todos_los_libros = Libro.objects.all()

    # Armamos el contexto para la plantilla
    contexto = {
        'libros': todos_los_libros
    }
    return render(request, 'libros.html', contexto)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def api_detalle_grupo(request, pk):
    try:
        grupo = Grupo.objects.get(pk=pk)
    except Grupo.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = GrupoSerializer(grupo)
        return Response(serializer.data)

    elif request.method in ['PUT', 'PATCH']:
        serializer = GrupoSerializer(
            grupo,
            data=request.data,
            partial=(request.method == 'PATCH')
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        grupo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)