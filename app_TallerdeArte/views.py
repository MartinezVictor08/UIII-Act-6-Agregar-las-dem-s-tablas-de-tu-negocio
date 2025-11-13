from django.shortcuts import render, redirect
from .models import Instructor

# Página de inicio
def inicio_TallerdeArte(request):
    return render(request, 'inicio.html')


# Agregar instructor
def agregar_instructor(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        apellido = request.POST['apellido']
        especialidad = request.POST['especialidad']
        telefono = request.POST['telefono']
        correo = request.POST['correo']
        experiencia_anios = request.POST['experiencia_anios']
        sueldo = request.POST['sueldo']

        nuevo = Instructor(
            nombre=nombre,
            apellido=apellido,
            especialidad=especialidad,
            telefono=telefono,
            correo=correo,
            experiencia_anios=experiencia_anios,
            sueldo=sueldo
        )
        nuevo.save()
        return redirect('ver_instructor')
    return render(request, 'instructor/agregar_instructor.html')


# Ver instructores
def ver_instructor(request):
    instructores = Instructor.objects.all()
    return render(request, 'instructor/ver_instructor.html', {'instructores': instructores})


# Actualizar instructor
def actualizar_instructor(request, id):
    instructor = Instructor.objects.get(instructor_id=id)
    return render(request, 'instructor/actualizar_instructor.html', {'instructor': instructor})


# Realizar actualización
def realizar_actualizacion_instructor(request, id):
    instructor = Instructor.objects.get(instructor_id=id)
    if request.method == 'POST':
        instructor.nombre = request.POST['nombre']
        instructor.apellido = request.POST['apellido']
        instructor.especialidad = request.POST['especialidad']
        instructor.telefono = request.POST['telefono']
        instructor.correo = request.POST['correo']
        instructor.experiencia_anios = request.POST['experiencia_anios']
        instructor.sueldo = request.POST['sueldo']
        instructor.save()
        return redirect('ver_instructor')
    return redirect('ver_instructor')


# Borrar instructor
def borrar_instructor(request, id):
    instructor = get_object_or_404(Instructor, pk=id)

    if request.method == 'POST':
        instructor.delete()
        return redirect('ver_instructor')

    # 👇 Aquí se muestra la página de confirmación antes de borrar
    return render(request, 'instructor/borrar_instructor.html', {'instructor': instructor})





from django.shortcuts import render, redirect, get_object_or_404
from .models import Material, Curso

from .models import Curso, Proveedor, Material

def agregar_material(request):
    cursos = Curso.objects.all()
    proveedores = Proveedor.objects.all()

    if request.method == 'POST':
        curso_id = request.POST.get('curso')
        proveedor_id = request.POST.get('proveedor')

        curso = Curso.objects.get(pk=curso_id) if curso_id else None
        proveedor = Proveedor.objects.get(pk=proveedor_id) if proveedor_id else None

        Material.objects.create(
            nombre_material=request.POST.get('nombre_material'),
            tipo=request.POST.get('tipo'),
            marca=request.POST.get('marca'),
            cantidad_stock=request.POST.get('cantidad_stock'),
            costo_unitario=request.POST.get('costo_unitario'),
            descripcion=request.POST.get('descripcion'),
            curso=curso,
            proveedor=proveedor
        )
        return redirect('ver_material')

    return render(request, 'material/agregar_material.html', {'cursos': cursos, 'proveedores': proveedores})


# Ver materiales (lista)
def ver_material(request):
    materiales = Material.objects.select_related('proveedor', 'curso').all().order_by('material_id')
    return render(request, 'material/ver_material.html', {'materiales': materiales})


# Mostrar formulario de actualización
from django.shortcuts import render, get_object_or_404, redirect
from .models import Material, Curso, Proveedor

def actualizar_material(request, material_id):
    material = get_object_or_404(Material, pk=material_id)
    cursos = Curso.objects.all()
    proveedores = Proveedor.objects.all()  # 👈 Agregado

    return render(request, 'material/actualizar_material.html', {
        'material': material,
        'cursos': cursos,
        'proveedores': proveedores  # 👈 Se envía al template
    })

# Procesar actualización
from django.shortcuts import get_object_or_404, redirect
from .models import Material, Curso, Proveedor

def realizar_actualizacion_material(request, material_id):
    material = get_object_or_404(Material, pk=material_id)

    if request.method == 'POST':
        material.nombre_material = request.POST.get('nombre_material')
        material.tipo = request.POST.get('tipo')
        material.marca = request.POST.get('marca')
        material.cantidad_stock = request.POST.get('cantidad_stock') or 0
        material.costo_unitario = request.POST.get('costo_unitario') or 0
        material.descripcion = request.POST.get('descripcion')

        # 🔹 Asignar proveedor correctamente
        proveedor_id = request.POST.get('proveedor')
        if proveedor_id:
            try:
                material.proveedor = Proveedor.objects.get(pk=proveedor_id)
            except Proveedor.DoesNotExist:
                material.proveedor = None
        else:
            material.proveedor = None

        # 🔹 Asignar curso correctamente
        curso_id = request.POST.get('curso')
        if curso_id:
            try:
                material.curso = Curso.objects.get(pk=curso_id)
            except Curso.DoesNotExist:
                material.curso = None
        else:
            material.curso = None

        material.save()
        return redirect('ver_material')

    return redirect('ver_material')



# Borrar material (confirmación y borrado)
def borrar_material(request, material_id):
    material = get_object_or_404(Material, pk=material_id)
    if request.method == 'POST':
        material.delete()
        return redirect('ver_material')
    return render(request, 'material/borrar_material.html', {'material': material})


from django.shortcuts import render, redirect, get_object_or_404
from .models import Curso, Instructor

# Agregar curso
def agregar_curso(request):
    instructores = Instructor.objects.all().order_by('nombre')
    if request.method == 'POST':
        nombre_curso = request.POST.get('nombre_curso')
        descripcion = request.POST.get('descripcion')
        salon_num = request.POST.get('salon_num') or 0
        duracion_semanas = request.POST.get('duracion_semanas') or 0
        costo = request.POST.get('costo') or 0
        fecha_inicio = request.POST.get('fecha_inicio')  # formato YYYY-MM-DD
        cupo_maximo = request.POST.get('cupo_maximo') or 0
        instructor_id = request.POST.get('instructor')  # id seleccionado del combobox

        instructor_obj = None
        if instructor_id:
            try:
                instructor_obj = Instructor.objects.get(pk=instructor_id)
            except Instructor.DoesNotExist:
                instructor_obj = None

        Curso.objects.create(
            nombre_curso=nombre_curso,
            descripcion=descripcion,
            salon_num=salon_num,
            duracion_semanas=duracion_semanas,
            costo=costo,
            fecha_inicio=fecha_inicio,
            cupo_maximo=cupo_maximo,
            instructor=instructor_obj
        )
        return redirect('ver_curso')

    return render(request, 'curso/agregar_curso.html', {'instructores': instructores})

# Ver lista de cursos
def ver_curso(request):
    cursos = Curso.objects.all().order_by('curso_id')
    return render(request, 'curso/ver_curso.html', {'cursos': cursos})

# Mostrar formulario de actualización
def actualizar_curso(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    instructores = Instructor.objects.all().order_by('nombre')
    return render(request, 'curso/actualizar_curso.html', {'curso': curso, 'instructores': instructores})

# Procesar actualización
def realizar_actualizacion_curso(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    if request.method == 'POST':
        curso.nombre_curso = request.POST.get('nombre_curso')
        curso.descripcion = request.POST.get('descripcion')
        curso.salon_num = request.POST.get('salon_num') or 0
        curso.duracion_semanas = request.POST.get('duracion_semanas') or 0
        curso.costo = request.POST.get('costo') or 0
        curso.fecha_inicio = request.POST.get('fecha_inicio') or curso.fecha_inicio
        curso.cupo_maximo = request.POST.get('cupo_maximo') or 0

        # ✅ ACTUALIZAR INSTRUCTOR CORRECTAMENTE
        instructor_id = request.POST.get('instructor')
        if instructor_id:
            try:
                instructor = Instructor.objects.get(pk=instructor_id)
                curso.instructor = instructor
            except Instructor.DoesNotExist:
                pass

        curso.save()
        return redirect('ver_curso')
    instructores = Instructor.objects.all()

    return redirect('ver_curso')


# Borrar curso (confirmación)
def borrar_curso(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    if request.method == 'POST':
        curso.delete()
        return redirect('ver_curso')
    return render(request, 'curso/borrar_curso.html', {'curso': curso})


from .models import Proveedor, Estudiante, Inscripcion, Curso

# ===========================
# CRUD PROVEEDOR
# ===========================
def ver_proveedor(request):
    proveedores = Proveedor.objects.all()
    return render(request, 'proveedor/ver_proveedor.html', {'proveedores': proveedores})

def agregar_proveedor(request):
    if request.method == 'POST':
        Proveedor.objects.create(
            nombre=request.POST.get('nombre'),
            email=request.POST.get('email'),
            numero=request.POST.get('numero'),
            ciudad=request.POST.get('ciudad'),
            estado=request.POST.get('estado'),
        )
        return redirect('ver_proveedor')
    return render(request, 'proveedor/agregar_proveedor.html')

def actualizar_proveedor(request, proveedor_id):
    proveedor = Proveedor.objects.get(pk=proveedor_id)
    return render(request, 'proveedor/actualizar_proveedor.html', {'proveedor': proveedor})

def realizar_actualizacion_proveedor(request, proveedor_id):
    proveedor = Proveedor.objects.get(pk=proveedor_id)
    proveedor.nombre = request.POST.get('nombre')
    proveedor.email = request.POST.get('email')
    proveedor.numero = request.POST.get('numero')
    proveedor.ciudad = request.POST.get('ciudad')
    proveedor.estado = request.POST.get('estado')
    proveedor.save()
    return redirect('ver_proveedor')

def borrar_proveedor(request, proveedor_id):
    # Usamos get_object_or_404 para buscar el proveedor por su ID
    proveedor = get_object_or_404(Proveedor, pk=proveedor_id)

    if request.method == 'POST':
        # 2. Si el método es POST (el usuario confirmó la eliminación):
        proveedor.delete()
        return redirect('ver_proveedor')

    # 1. Si el método es GET (el usuario acaba de entrar a la página):
    #    Mostrar la plantilla de confirmación.
    return render(request, 'proveedor/borrar_proveedor.html', {'proveedor': proveedor})


# ===========================
# CRUD ESTUDIANTE
# ===========================
def ver_estudiante(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'estudiante/ver_estudiante.html', {'estudiantes': estudiantes})

def agregar_estudiante(request):
    if request.method == 'POST':
        Estudiante.objects.create(
            nombre=request.POST.get('nombre'),
            apellido=request.POST.get('apellido'),
            fecha_nacimiento=request.POST.get('fecha_nacimiento'),
            email=request.POST.get('email'),
            telefono=request.POST.get('telefono'),
        )
        return redirect('ver_estudiante')
    return render(request, 'estudiante/agregar_estudiante.html')

def actualizar_estudiante(request, estudiante_id):
    estudiante = Estudiante.objects.get(pk=estudiante_id)
    return render(request, 'estudiante/actualizar_estudiante.html', {'estudiante': estudiante})

def realizar_actualizacion_estudiante(request, estudiante_id):
    estudiante = Estudiante.objects.get(pk=estudiante_id)
    estudiante.nombre = request.POST.get('nombre')
    estudiante.apellido = request.POST.get('apellido')
    
    fecha_nacimiento = request.POST.get('fecha_nacimiento')
    if fecha_nacimiento:  # Solo actualiza si el usuario ingresó una fecha válida
        estudiante.fecha_nacimiento = fecha_nacimiento

    estudiante.email = request.POST.get('email')
    estudiante.telefono = request.POST.get('telefono')
    estudiante.save()
    return redirect('ver_estudiante')

def borrar_estudiante(request, estudiante_id):
    # Usamos get_object_or_404 para manejar el error si el ID no existe
    estudiante = get_object_or_404(Estudiante, pk=estudiante_id)

    if request.method == 'POST':
        # 2. Si el método es POST (el usuario confirmó la eliminación):
        estudiante.delete()
        return redirect('ver_estudiante')

    # 1. Si el método es GET (el usuario acaba de entrar a la página):
    #    Mostrar la plantilla de confirmación.
    return render(request, 'estudiante/borrar_estudiante.html', {'estudiante': estudiante})


# ===========================
# CRUD INSCRIPCIÓN
# ===========================
def ver_inscripcion(request):
    inscripciones = Inscripcion.objects.all()
    return render(request, 'inscripcion/ver_inscripcion.html', {'inscripciones': inscripciones})

def agregar_inscripcion(request):
    if request.method == 'POST':
        estudiante_id = request.POST.get('estudiante')
        curso_id = request.POST.get('curso')
        estudiante = Estudiante.objects.get(pk=estudiante_id)
        curso = Curso.objects.get(pk=curso_id)

        Inscripcion.objects.create(
            estudiante=estudiante,
            curso=curso,
            fecha_inscripcion=request.POST.get('fecha_inscripcion'),
            monto_pagado=request.POST.get('monto_pagado'),
            estado_pago=request.POST.get('estado_pago'),
        )
        return redirect('ver_inscripcion')

    estudiantes = Estudiante.objects.all()
    cursos = Curso.objects.all()
    return render(request, 'inscripcion/agregar_inscripcion.html', {'estudiantes': estudiantes, 'cursos': cursos})

def borrar_inscripcion(request, inscripcion_id):
    # 1. Obtener la inscripción (usamos get_object_or_404 por seguridad)
    inscripcion = get_object_or_404(Inscripcion, pk=inscripcion_id)

    if request.method == 'POST':
        # 2. Si el método es POST (el usuario presionó "Sí, eliminar"):
        inscripcion.delete()
        return redirect('ver_inscripcion')

    # 3. Si el método es GET (el usuario acaba de entrar a la página):
    #    Mostrar la plantilla de confirmación (tu HTML).
    return render(request, 'inscripcion/borrar_inscripcion.html', {'inscripcion': inscripcion})
def actualizar_inscripcion(request, inscripcion_id):
    inscripcion = Inscripcion.objects.get(pk=inscripcion_id)
    estudiantes = Estudiante.objects.all()
    cursos = Curso.objects.all()
    return render(request, 'inscripcion/actualizar_inscripcion.html', {
        'inscripcion': inscripcion,
        'estudiantes': estudiantes,
        'cursos': cursos
    })


def realizar_actualizacion_inscripcion(request, inscripcion_id):
    inscripcion = Inscripcion.objects.get(pk=inscripcion_id)
    inscripcion.estudiante_id = request.POST.get('estudiante')
    inscripcion.curso_id = request.POST.get('curso')

    fecha_inscripcion = request.POST.get('fecha_inscripcion')
    if fecha_inscripcion:  # Evita error si está vacía
        inscripcion.fecha_inscripcion = fecha_inscripcion

    inscripcion.monto_pagado = request.POST.get('monto_pagado')
    inscripcion.estado_pago = request.POST.get('estado_pago')
    inscripcion.save()
    return redirect('ver_inscripcion')