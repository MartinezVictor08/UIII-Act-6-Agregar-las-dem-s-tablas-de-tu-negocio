from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_TallerdeArte, name='inicio_TallerdeArte'),
    path('agregar_instructor/', views.agregar_instructor, name='agregar_instructor'),
    path('ver_instructor/', views.ver_instructor, name='ver_instructor'),
    path('actualizar_instructor/<int:id>/', views.actualizar_instructor, name='actualizar_instructor'),
    path('realizar_actualizacion_instructor/<int:id>/', views.realizar_actualizacion_instructor, name='realizar_actualizacion_instructor'),
    path('borrar_instructor/<int:id>/', views.borrar_instructor, name='borrar_instructor'),

    path('agregar_material/', views.agregar_material, name='agregar_material'),
    path('ver_material/', views.ver_material, name='ver_material'),
    path('actualizar_material/<int:material_id>/', views.actualizar_material, name='actualizar_material'),
    path('realizar_actualizacion_material/<int:material_id>/', views.realizar_actualizacion_material, name='realizar_actualizacion_material'),
    path('borrar_material/<int:material_id>/', views.borrar_material, name='borrar_material'),

    path('agregar_curso/', views.agregar_curso, name='agregar_curso'),
    path('ver_curso/', views.ver_curso, name='ver_curso'),
    path('actualizar_curso/<int:curso_id>/', views.actualizar_curso, name='actualizar_curso'),
    path('realizar_actualizacion_curso/<int:curso_id>/', views.realizar_actualizacion_curso, name='realizar_actualizacion_curso'),
    path('borrar_curso/<int:curso_id>/', views.borrar_curso, name='borrar_curso'),

    # --- Proveedores ---
    path('agregar_proveedor/', views.agregar_proveedor, name='agregar_proveedor'),
    path('ver_proveedor/', views.ver_proveedor, name='ver_proveedor'),
    path('actualizar_proveedor/<int:proveedor_id>/', views.actualizar_proveedor, name='actualizar_proveedor'),
    path('realizar_actualizacion_proveedor/<int:proveedor_id>/', views.realizar_actualizacion_proveedor, name='realizar_actualizacion_proveedor'),
    path('borrar_proveedor/<int:proveedor_id>/', views.borrar_proveedor, name='borrar_proveedor'),

    # --- Estudiantes ---
    path('agregar_estudiante/', views.agregar_estudiante, name='agregar_estudiante'),
    path('ver_estudiante/', views.ver_estudiante, name='ver_estudiante'),
    path('actualizar_estudiante/<int:estudiante_id>/', views.actualizar_estudiante, name='actualizar_estudiante'),
    path('realizar_actualizacion_estudiante/<int:estudiante_id>/', views.realizar_actualizacion_estudiante, name='realizar_actualizacion_estudiante'),
    path('borrar_estudiante/<int:estudiante_id>/', views.borrar_estudiante, name='borrar_estudiante'),

    # --- Inscripciones ---
    path('agregar_inscripcion/', views.agregar_inscripcion, name='agregar_inscripcion'),
    path('ver_inscripcion/', views.ver_inscripcion, name='ver_inscripcion'),
    path('actualizar_inscripcion/<int:inscripcion_id>/', views.actualizar_inscripcion, name='actualizar_inscripcion'),
    path('realizar_actualizacion_inscripcion/<int:inscripcion_id>/', views.realizar_actualizacion_inscripcion, name='realizar_actualizacion_inscripcion'),
    path('borrar_inscripcion/<int:inscripcion_id>/', views.borrar_inscripcion, name='borrar_inscripcion'),
]


