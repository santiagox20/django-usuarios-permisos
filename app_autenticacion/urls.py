# app_autenticacion/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('autenticacion/', views.autenticacion, name='autenticacion'),
    path('cerrar-sesion/', views.cerrar_sesion, name='cerrar_sesion'),
    path('inicio/', views.inicio, name='inicio'),
    path('panel-admin/', views.admin_dashboard, name='admin_dashboard'),
    path('panel-vendedor/', views.vendedor_dashboard, name='vendedor_dashboard'),
    path('panel-cliente/', views.cliente_dashboard, name='cliente_dashboard'),
    path('usuarios-protegido/', views.lista_usuarios_permiso, name='lista_usuarios_permiso'),
    path('inicializar/', views.inicializar_datos, name='inicializar_datos'),
]