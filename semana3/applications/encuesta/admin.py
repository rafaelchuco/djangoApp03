from django.contrib import admin

from applications.encuesta.models import Opcion, Pregunta

# Register your models here.
admin.site.register(Pregunta)
admin.site.register(Opcion)
