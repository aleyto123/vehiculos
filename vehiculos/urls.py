from django.urls import path
from . import views

urlpatterns = [
    path('vehiculos/', views.lista_vehiculos, name='lista_vehiculos'),
    path('duenos/', views.lista_duenos, name='lista_duenos'),
]