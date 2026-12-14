from django.shortcuts import render, redirect, get_object_or_404
from .models import Evento
from .forms import EventoForm, ContactoForm
from django.utils import timezone
from django.contrib import messages
# Create your views here.
def buscar_eventos(request):
    eventos = Evento.objects.all().order_by('nombre')
    nombre = request.GET.get('nombre', '')

    if nombre:
        eventos = eventos.filter(nombre__icontains=nombre)

    return render(request, "eventos/buscar_eventos.html", {'eventos': eventos})

def nuevo_evento(request):
    if request.method == 'POST':
        formulario = EventoForm(request.POST, request.FILES)
        if formulario.is_valid():
            # nombre = formulario.cleaned_data['nombre']
            # direccion = formulario.cleaned_data['direccion']
            # aforo = formulario.cleaned_data['aforo']
            # evento = Evento.objects.create(
            #     nombre=nombre,
            #     direccion=direccion,
            #     aforo=aforo
            # )
            formulario.save()
            messages.success(request, 'Evento creado correctamente')
            return redirect('buscar_eventos')
    else:
        formulario = EventoForm()
    return render(request, 'eventos/evento_form.html', {'formulario': formulario})
    # mensaje = ''
    # if request.method == 'POST':
    #     nombre = request.POST.get('nombre', '')
    #     direccion = request.POST.get('direccion', '')
    #     aforo = request.POST.get('aforo', '')

    #     evento = Evento.objects.create(
    #         nombre=nombre,
    #         direccion=direccion,
    #         aforo=aforo
    #     )
    #     mensaje = f"Evento {evento} insertado correctamente en la base de datos"
    #     return redirect('buscar_eventos')
    
    # return render(request, 'eventos/nuevo_evento.html', {'mensaje': mensaje})

def editarEvento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == 'POST':
        formulario = EventoForm(request.POST, request.FILES ,instance=evento)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Evento actualizado correctamente')
            return redirect('detalleEvento', pk=evento.pk)
    else:
        formulario = EventoForm(instance=evento)
    return render(request, 'eventos/evento_form.html', {'formulario': formulario, 'action': 'edit'})

def contacto(request):
    if request.method == 'POST':
        formulario = ContactoForm(request.POST)
        if formulario.is_valid():
            contacto = formulario.save(commit=False)
            contacto.usuario_creacion = request.user
            contacto.fecha_creacion = timezone.now()
            contacto.save()
            messages.success(request, 'Mensaje enviado')
            return redirect('buscar_eventos')
    else:
        formulario = ContactoForm()
    return render(request, 'eventos/contacto.html', {'formulario': formulario})

def detalleEvento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    formulario = EventoForm(instance=evento)
    return render(request, 'eventos/evento_form.html', {'formulario': formulario, 'action': 'detail'})

def eliminarEvento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == 'POST':
        evento.delete()
        messages.success(request, 'Evento eliminado correctamente')
        return redirect('buscar_eventos')
    return render(request, 'eventos/eliminar_evento.html', {'evento': evento})