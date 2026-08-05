"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.contrib import auth
from django.urls import path
from core.models import Materia
from core.views import index, lista_alumnos, lista_materias #impotar ambas funciones de views  
from django.contrib.auth import logout #para actividad 18 de julio
from core import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='Index'),
    path('alumnos/', lista_alumnos, name='lista_alumnos'),
    path('materias/', lista_materias, name='lista_materias'), #ruta de la sesion 9
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('libros/', views.lista_libros, name='lista_libros'),
    path('api/grupos/', views.api_lista_grupos, name='api_lista_grupos'),
    path('api/grupos/<int:pk>/', views.api_detalle_grupo, name='api_detalle_grupo'),
    path('api/estudiantes/', views.api_lista_estudiantes, name='api_lista_estudiantes'),
    path('api/estudiantes/<int:pk>/', views.api_detalle_estudiante, name='api_detalle_estudiante'),
    path('api/profesores/', views.api_lista_profesores, name='api_lista_profesores'),
    path('api/profesores/<int:pk>/', views.api_detalle_profesor, name='api_detalle_profesor'),
    path('api/materias/', views.api_lista_materias, name='api_lista_materias'),
    path('api/materias/<int:pk>/', views.api_detalle_materia, name='api_detalle_materia'),
    path('api/libros/', views.api_lista_libros, name='api_lista_libros'),
    path('api/libros/<int:pk>/', views.api_detalle_libro, name='api_detalle_libro'),
]
