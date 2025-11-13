from django.contrib import admin
from .models import Instructor, Curso, Material, Proveedor, Estudiante, Inscripcion

admin.site.register(Instructor)
admin.site.register(Curso)
admin.site.register(Material)
admin.site.register(Proveedor)
admin.site.register(Estudiante)
admin.site.register(Inscripcion)
