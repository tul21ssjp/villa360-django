from django.contrib import admin
from .models import LugarTuristico, Artesano, MensajeContacto


@admin.register(LugarTuristico)
class LugarTuristicoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "categoria", "ubicacion", "destacado")
    list_filter = ("categoria", "destacado")
    search_fields = ("nombre", "ubicacion", "descripcion")


@admin.register(Artesano)
class ArtesanoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "producto", "comunidad", "telefono", "correo")
    list_filter = ("producto", "comunidad")
    search_fields = ("nombre", "comunidad")


@admin.register(MensajeContacto)
class MensajeContactoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "telefono", "correo", "fecha_envio")
    search_fields = ("nombre", "correo", "mensaje")
