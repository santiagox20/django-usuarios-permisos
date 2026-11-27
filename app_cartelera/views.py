

# Create your views here.

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.core.exceptions import PermissionDenied
from .models import Pelicula

@never_cache
@login_required
def guardar_pelicula(request):
    if not (request.user.groups.filter(name="Administrador").exists() or request.user.is_superuser):
        raise PermissionDenied("Solo el Administrador puede registrar películas en cartelera.")

    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        imagen = request.FILES.get('imagen')

        if titulo and imagen:
            Pelicula.objects.create(titulo=titulo, imagen=imagen)
            return redirect('ver_peliculas')  # Redirige de una para evitar duplicados con F5

    return render(request, 'guardar_pelicula.html')

@never_cache
@login_required
def ver_peliculas(request):
    peliculas = Pelicula.objects.all().order_by('-id')
    return render(request, 'ver_peliculas.html', {'peliculas': peliculas})