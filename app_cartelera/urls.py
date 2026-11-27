# app_cartelera/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('guardar_pelicula', views.guardar_pelicula, name='guardar_pelicula'),
    path('ver_peliculas', views.ver_peliculas, name='ver_peliculas'),
]