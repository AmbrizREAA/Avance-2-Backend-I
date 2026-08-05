from django.db import models



# Create your models here.

class Grupo(models.Model):

    nombre = models.CharField(max_length=50) #Ejemplo: "Sistemas 4to Cuatrimestre"
    salon = models.CharField(max_length=10)

    def __str__(self):
        return self.nombre



class Estudiante(models.Model):

    nombre = models.CharField(max_length=100)
    matricula = models.CharField(max_length=20, unique=True)
    # Relacion foreign key (un estudiante tiene un grupo)
    grupo = models.ForeignKey(Grupo, on_delete=models.CASCADE, related_name="estudiantes")
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre



class Profesor(models.Model):

    nombre = models.CharField(max_length=100)
    cubiculo = models.CharField(max_length=20)
    correo = models.EmailField()

    def __str__(self):
        return self.nombre



class Materia(models.Model):

    nombre = models.CharField(max_length=100)
    codigo = models.CharField(max_length=10, unique=True)
    creditos = models.IntegerField()
    profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE, related_name="materias")

    def __str__(self):
        return self.nombre



class Libro(models.Model):

    nombre = models.CharField(max_length=100)
    autor = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre



class Usuario(models.Model):

    TIPO_CHOICES = [

        ('estudiante', 'Estudiante'),
        ('profesor', 'Profesor'),
        ('admin', 'Administrador'),

    ]

    nombre = models.CharField(max_length=100)
    correo = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='estudiante')

    def __str__(self):

        return self.nombre

