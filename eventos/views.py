from django.shortcuts import render, redirect
from .models import Evento

# Create your views here.
def buscar_eventos(request):
    eventos = Evento.objects.all().order_by('nombre')
    nombre = request.GET.get('nombre', '')

    if nombre:
        eventos = eventos.filter(nombre__icontains=nombre)

    return render(request, "eventos/buscar_eventos.html", {'eventos': eventos, 'nombre': nombre})

def nuevo_evento(request):
    mensaje = ''
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '')
        direccion = request.POST.get('direccion', '')
        aforo = request.POST.get('aforo', '')

        evento = Evento.objects.create(
            nombre=nombre,
            direccion=direccion,
            aforo=aforo
        )
        mensaje = f"Evento {evento} insertado correctamente en la base de datos"
        return redirect('buscar_eventos')
    
    return render(request, 'eventos/nuevo_evento.html', {'mensaje': mensaje})

