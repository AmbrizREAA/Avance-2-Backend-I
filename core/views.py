from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from datetime import datetime
from .models import Estudiante, Grupo, Profesor, Materia, Libro #importacioon obligatoria de MODELOS
from .serializer import EstudianteSerializer, GrupoSerializer, ProfesorSerializer, MateriaSerializer, LibroSerializer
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

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def api_detalle_estudiante(request, pk):
    try:
        estudiante = Estudiante.objects.get(pk=pk)
    except Estudiante.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = EstudianteSerializer(estudiante)
        return Response(serializer.data)

    elif request.method in ['PUT', 'PATCH']:
        serializer = EstudianteSerializer(
            estudiante,
            data=request.data,
            partial=(request.method == 'PATCH')
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        estudiante.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def api_detalle_profesor(request, pk):
    try:
        profesor = Profesor.objects.get(pk=pk)
    except Profesor.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = ProfesorSerializer(profesor)
        return Response(serializer.data)

    elif request.method in ['PUT', 'PATCH']:
        serializer = ProfesorSerializer(
            profesor,
            data=request.data,
            partial=(request.method == 'PATCH')
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        profesor.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def api_detalle_materia(request, pk):
    try:
        materia = Materia.objects.get(pk=pk)
    except Materia.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = MateriaSerializer(materia)
        return Response(serializer.data)

    elif request.method in ['PUT', 'PATCH']:
        serializer = MateriaSerializer(
            materia,
            data=request.data,
            partial=(request.method == 'PATCH')
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        materia.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def api_detalle_libro(request, pk):
    try:
        libro = Libro.objects.get(pk=pk)
    except Libro.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = LibroSerializer(libro)
        return Response(serializer.data)

    elif request.method in ['PUT', 'PATCH']:
        serializer = LibroSerializer(
            libro,
            data=request.data,
            partial=(request.method == 'PATCH')
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        libro.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
@api_view(['GET', 'POST'])
def api_lista_grupos(request):
    if request.method == 'GET':
        grupos = Grupo.objects.all()
        serializer = GrupoSerializer(grupos, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = GrupoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'POST'])
def api_lista_estudiantes(request):
    if request.method == 'GET':
        estudiantes = Estudiante.objects.all()
        serializer = EstudianteSerializer(estudiantes, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = EstudianteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'POST'])
def api_lista_profesores(request):
    if request.method == 'GET':
        profesores = Profesor.objects.all()
        serializer = ProfesorSerializer(profesores, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ProfesorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'POST'])
def api_lista_materias(request):
    if request.method == 'GET':
        materias = Materia.objects.all()
        serializer = MateriaSerializer(materias, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = MateriaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'POST'])
def api_lista_libros(request):
    if request.method == 'GET':
        libros = Libro.objects.all()
        serializer = LibroSerializer(libros, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = LibroSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
