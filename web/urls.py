from django.urls import path
from . import views

app_name = "web"

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("lugares/", views.lugares_lista, name="lugares"),
    path("lugares/nuevo/", views.lugar_crear, name="lugar_crear"),
    path("lugares/<slug:slug>/", views.lugar_detalle, name="lugar_detalle"),
    path("lugares/<slug:slug>/editar/", views.lugar_editar, name="lugar_editar"),
    path("lugares/<slug:slug>/eliminar/", views.lugar_eliminar, name="lugar_eliminar"),
    path("contacto/", views.contacto, name="contacto"),
]
