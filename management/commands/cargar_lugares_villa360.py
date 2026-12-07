from django.core.management.base import BaseCommand
from web.models import LugarTuristico, Artesano


class Command(BaseCommand):
    help = "Carga los lugares turísticos y artesanos iniciales de Villa 360"

    def handle(self, *args, **kwargs):
        lugares = [
            {
                "nombre": "Santuario de la Mariposa Monarca",
                "categoria": "natural",
                "ubicacion": "Villa de Allende, Estado de México",
                "descripcion": "Bosques de oyamel y pino donde cada temporada invernal llegan miles de mariposas monarca.",
                "imagen_estatica": "Fondo turismo.jpeg",
            },
            {
                "nombre": "Comunidad Mazahua de San Felipe Santiago",
                "categoria": "cultural",
                "ubicacion": "San Felipe Santiago, Villa de Allende",
                "descripcion": "Espacio vivo de preservación de la lengua jñatrjo, bordados tradicionales, música y comunidad.",
                "imagen_estatica": "image mazahuas historia.jpg",
            },
            {
                "nombre": "Plaza Principal y Letras de Villa de Allende",
                "categoria": "historico",
                "ubicacion": "Cabecera Municipal, Villa de Allende",
                "descripcion": "Punto de encuentro tradicional con arquitectura local, letras monumentales y celebraciones comunitarias.",
                "imagen_estatica": "Fondo2.jpeg",
            },
            {
                "nombre": "Talleres Textiles y de Cestería Mazahua",
                "categoria": "cultural",
                "ubicacion": "Villa de Allende, Estado de México",
                "descripcion": "Elaboración artesanal de rebozos, faldas, bordados, canastas y piezas tejidas con fibras naturales.",
                "imagen_estatica": "rebozos.jpg",
            },
            {
                "nombre": "Cocina Tradicional y Sabores de la Milpa",
                "categoria": "gastronomico",
                "ubicacion": "Villa de Allende, Estado de México",
                "descripcion": "Platillos y bebidas tradicionales como mole rojo, tamales, quelites, atole de maíz, sende y dulce de calabaza.",
                "imagen_estatica": "comida.jpg",
            },
        ]

        creados = 0
        for item in lugares:
            _, created = LugarTuristico.objects.get_or_create(
                nombre=item["nombre"],
                defaults=item,
            )
            if created:
                creados += 1

        Artesano.objects.get_or_create(
            nombre="María Guadalupe Hernández",
            defaults={
                "telefono": "7221234567",
                "comunidad": "San Felipe Santiago",
                "producto": "Textiles",
                "correo": "lupita.mazahua@ejemplo.com",
                "comentario": "Bordado tradicional mazahua en textiles, servilletas y prendas de uso diario.",
            },
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Listo. Lugares nuevos: {creados}. Total de lugares en BD: {LugarTuristico.objects.count()}"
            )
        )
