from django.contrib import admin
from .models import Lugar, MensajeContacto


@admin.register(Lugar)
class LugarAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "categoria", "ubicacion", "destacado", "fecha_registro")
    list_filter = ("categoria", "destacado")
    search_fields = ("nombre", "descripcion", "ubicacion")
    prepopulated_fields = {"slug": ("nombre",)}
    list_editable = ("destacado",)


@admin.register(MensajeContacto)
class MensajeContactoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "correo", "asunto", "atendido", "fecha_envio")
    list_filter = ("atendido", "fecha_envio")
    search_fields = ("nombre", "correo", "asunto", "mensaje")
    list_editable = ("atendido",)
