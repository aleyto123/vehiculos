from django.shortcuts import render
from .models import Vehiculo, Dueno

# Listado de vehículos
def lista_vehiculos(request):
    vehiculos = Vehiculo.objects.all()
    return render(request, 'vehiculos/lista_vehiculos.html', {'vehiculos': vehiculos})


# Listado de dueños
def lista_duenos(request):
    duenos = Dueno.objects.all()
    return render(request, 'vehiculos/lista_duenos.html', {'duenos': duenos})