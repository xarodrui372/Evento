from django import forms
from django.db import models
from .models import Lugar, Evento, Contacto
class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = '__all__'
        labels = {'direccion': 'Dirección del evento:'}
        widgets = {
            'fecha': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d'
            ),
        }
    def clean_precio(self):
        precio = self.cleaned_data['precio']

        if precio < 0:
            raise forms.ValidationError('El error no puede ser negativo')
        return precio

class ContactoForm(forms.ModelForm):
    class Meta():
        model = Contacto
        fields = '__all__'
        exclude = ['fecha_creacion', 'usuario_creacion']