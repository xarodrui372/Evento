from django.urls import path
from . import views

urlpatterns = [
    path('', views.buscar_eventos, name='buscar_eventos'),
    path('evento/nuevo', views.nuevo_evento, name='nuevo_evento'),
    path('evento/editar/<int:pk>', views.editarEvento, name='editarEvento'),
    path('contacto/nuevo', views.contacto, name='contacto'),
    path('evento/detalleEvento/<int:pk>', views.detalleEvento, name='detalleEvento'),
    path('evento/eliminar/<int:pk>', views.eliminarEvento, name='eliminarEvento'),
]