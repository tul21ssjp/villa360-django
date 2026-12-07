from django.core.management.base import BaseCommand
from web.models import Lugar


class Command(BaseCommand):
    help = "Carga los 5 lugares iniciales de la comunidad para Villa 360"

    def handle(self, *args, **options):
        datos_iniciales = [
            {
                "nombre": "Plaza principal",
                "categoria": "plazas",
                "ubicacion": "Centro de la comunidad",
                "descripcion": "Espacio central de nuestra comunidad, punto de encuentro cultural, festivo y familiar.",
                "imagen_estatica": "web/img/plaza-principal.jpg",
                "destacado": True,
            },
            {
                "nombre": "Mercado municipal",
                "categoria": "mercados",
                "ubicacion": "Zona centro",
                "descripcion": "Lugar de comercio y convivencia para las familias, con gastronomía local y productos tradicionales.",
                "imagen_estatica": "web/img/mercado-municipal.jpg",
                "destacado": True,
            },
            {
                "nombre": "Unidad deportiva",
                "categoria": "unidades_deportivas",
                "ubicacion": "Barrio deportivo",
                "descripcion": "Espacio destinado a actividades deportivas, recreación física y torneos comunitarios.",
                "imagen_estatica": "web/img/unidad-deportiva.jpg",
                "destacado": True,
            },
            {
                "nombre": "Parque y mirador natural",
                "categoria": "parques",
                "ubicacion": "Zona boscosa",
                "descripcion": "Espacio recreativo y natural rodeado de áreas verdes, senderos y vistas panorámicas.",
                "imagen_estatica": "web/img/parque-natural.jpg",
                "destacado": True,
            },
            {
                "nombre": "Biblioteca y sitio histórico",
                "categoria": "bibliotecas",
                "ubicacion": "Corazón histórico",
                "descripcion": "Espacio cultural, educativo y de memoria histórica abierto a estudiantes, vecinos y visitantes.",
                "imagen_estatica": "web/img/biblioteca-historica.jpg",
                "destacado": True,
            },
        ]

        creados = 0
        for item in datos_iniciales:
            _, created = Lugar.objects.get_or_create(
                nombre=item["nombre"],
                defaults=item,
            )
            if created:
                creados += 1

        self.stdout.write(
            self.style.SUCCESS(f"Proceso completado. Lugares creados: {creados} (Total en BD: {Lugar.objects.count()}).")
        )
