from django.db import models

# ==========================================
# MODELO: INSTRUCTOR (ya existente)
# ==========================================
class Instructor(models.Model):
    instructor_id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)
    correo = models.EmailField()
    experiencia_anios = models.IntegerField(default=0)
    sueldo = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# ==========================================
# MODELO: CURSO
# ==========================================
class Curso(models.Model):
    curso_id = models.AutoField(primary_key=True)
    nombre_curso = models.CharField(max_length=100)
    descripcion = models.TextField()
    salon_num = models.IntegerField()
    duracion_semanas = models.PositiveIntegerField()
    costo = models.DecimalField(max_digits=8, decimal_places=2)
    fecha_inicio = models.DateField()
    cupo_maximo = models.PositiveIntegerField()
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, related_name='cursos')

    def __str__(self):
        return self.nombre_curso


# ==========================================
# MODELO: PROVEEDOR
# ==========================================
class Proveedor(models.Model):
    proveedor_id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    numero = models.IntegerField()
    ciudad = models.CharField(max_length=255)
    estado = models.CharField(max_length=255)

    def __str__(self):
        return self.nombre


# ==========================================
# MODELO: ESTUDIANTE
# ==========================================
class Estudiante(models.Model):
    estudiante_id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=255)
    apellido = models.CharField(max_length=255)
    fecha_nacimiento = models.DateField()
    email = models.CharField(max_length=255)
    telefono = models.IntegerField()

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# ==========================================
# MODELO: INSCRIPCIÓN
# ==========================================
class Inscripcion(models.Model):
    inscripcion_id = models.AutoField(primary_key=True)
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name='inscripciones')
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='inscripciones')
    fecha_inscripcion = models.DateField()
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2)
    estado_pago = models.CharField(max_length=255)

    def __str__(self):
        return f"Inscripción {self.inscripcion_id} - {self.estudiante.nombre} en {self.curso.nombre_curso}"


# ==========================================
# MODELO: MATERIAL
# ==========================================
class Material(models.Model):
    material_id = models.AutoField(primary_key=True)
    nombre_material = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50)
    marca = models.CharField(max_length=50)
    cantidad_stock = models.PositiveIntegerField()
    costo_unitario = models.DecimalField(max_digits=8, decimal_places=2)
    descripcion = models.TextField()
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='materiales', null=True, blank=True)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE, related_name='materiales', null=True, blank=True)

    def __str__(self):
        return self.nombre_material
