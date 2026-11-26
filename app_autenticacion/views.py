# app_autenticacion/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.cache import never_cache
from django.contrib.auth.models import User, Group, Permission

# 1. Ruta auxiliar para crear los grupos y usuarios de prueba automáticamente
def inicializar_datos(request):
    grupo_admin, _ = Group.objects.get_or_create(name="Administrador")
    grupo_vendedor, _ = Group.objects.get_or_create(name="Vendedor")
    grupo_cliente, _ = Group.objects.get_or_create(name="Cliente")

    permiso_ver = Permission.objects.get(codename='view_user')
    grupo_admin.permissions.add(permiso_ver)

    if not User.objects.filter(username="santi_admin").exists():
        u1 = User.objects.create_user(username="santi_admin", email="admin@sena.edu.co", password="Password123")
        u1.first_name = "Santiago"
        u1.last_name = "Admin"
        u1.save()
        u1.groups.add(grupo_admin)

    if not User.objects.filter(username="carlos_vendedor").exists():
        u2 = User.objects.create_user(username="carlos_vendedor", email="vendedor@sena.edu.co", password="Password123")
        u2.first_name = "Carlos"
        u2.last_name = "Vendedor"
        u2.save()
        u2.groups.add(grupo_vendedor)

    if not User.objects.filter(username="valeria_cliente").exists():
        u3 = User.objects.create_user(username="valeria_cliente", email="cliente@sena.edu.co", password="Password123")
        u3.first_name = "Valeria"
        u3.last_name = "Cliente"
        u3.save()
        u3.groups.add(grupo_cliente)

    return render(request, 'datos_listos.html')

# 2. Vista de Autenticación desde Front-End
@never_cache
def autenticacion(request):
    error = None
    if request.method == 'POST':
        username_form = request.POST.get('username')
        password_form = request.POST.get('password')

        if username_form and password_form:
            usuario = authenticate(request, username=username_form, password=password_form)
            if usuario is not None:
                login(request, usuario)

                if usuario.groups.filter(name="Administrador").exists():
                    return redirect("admin_dashboard")
                if usuario.groups.filter(name="Vendedor").exists():
                    return redirect("vendedor_dashboard")
                if usuario.groups.filter(name="Cliente").exists():
                    return redirect("cliente_dashboard")

                return redirect('inicio')
            else:
                error = "Credenciales inválidas. Verifica tu usuario y contraseña."
        else:
            error = "Por favor completa todos los campos."

    return render(request, 'autenticacion.html', {'error': error})

# 3. Cerrar Sesión
@never_cache
def cerrar_sesion(request):
    logout(request)
    return redirect('autenticacion')

# 4. Vista General Protegida
@never_cache
@login_required
def inicio(request):
    return render(request, 'inicio.html')

# 5. Dashboards por Grupo
@never_cache
@login_required
def admin_dashboard(request):
    return render(request, 'dashboard_rol.html', {
        'rol': 'Administrador',
        'color': 'danger',
        'descripcion': 'Acceso total al sistema, gestión de usuarios y configuración.'
    })

@never_cache
@login_required
def vendedor_dashboard(request):
    return render(request, 'dashboard_rol.html', {
        'rol': 'Vendedor',
        'color': 'warning',
        'descripcion': 'Acceso a facturación, inventario y registro de ventas.'
    })

@never_cache
@login_required
def cliente_dashboard(request):
    return render(request, 'dashboard_rol.html', {
        'rol': 'Cliente',
        'color': 'info',
        'descripcion': 'Acceso al catálogo de productos y estado de tus pedidos.'
    })

# 6. Vista Protegida por Permiso Específico
@never_cache
@login_required
@permission_required('auth.view_user', raise_exception=True)
def lista_usuarios_permiso(request):
    usuarios = User.objects.all()
    return render(request, 'usuarios_permiso.html', {'usuarios': usuarios})