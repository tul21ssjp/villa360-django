from django.db import models
from django.utils.text import slugify


class Lugar(models.Model):
    CATEGORIAS = [
        ("plazas", "Plazas"),
        ("parques", "Parques"),
        ("bibliotecas", "Bibliotecas"),
        ("mercados", "Mercados"),
        ("unidades_deportivas", "Unidades deportivas"),
        ("sitios_historicos", "Sitios históricos"),
        ("espacios_naturales", "Espacios naturales"),
        ("lugares_turisticos", "Lugares turísticos"),
        ("instituciones", "Instituciones"),
        ("servicios_comunitarios", "Servicios comunitarios"),
    ]

    nombre = models.CharField(max_length=140, verbose_name="Nombre del lugar")
    slug = models.SlugField(max_length=160, unique=True, blank=True)
    categoria = models.CharField(
        max_length=40,
        choices=CATEGORIAS,
        default="lugares_turisticos",
        verbose_name="Categoría",
    )
    ubicacion = models.CharField(
        max_length=180,
        blank=True,
        default="Villa de Allende / Villa Victoria",
        verbose_name="Ubicación o referencia",
    )
    descripcion = models.TextField(verbose_name="Descripción")
    imagen = models.ImageField(
        upload_to="lugares/",
        blank=True,
        null=True,
        verbose_name="Imagen representativa (.jpg)",
    )
    imagen_estatica = models.CharField(
        max_length=120,
        blank=True,
        default="web/img/lugar-default.jpg",
        verbose_name="Ruta de imagen en static/ (respaldo)",
    )
    destacado = models.BooleanField(default=True, verbose_name="Destacado en inicio")
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]
        verbose_name = "Lugar"
        verbose_name_plural = "Lugares"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.nombre) or "lugar"
            slug_candidate = base_slug
            counter = 1
            while Lugar.objects.filter(slug=slug_candidate).exclude(pk=self.pk).exists():
                slug_candidate = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug_candidate
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nombre} ({self.get_categoria_display()})"


class MensajeContacto(models.Model):
    nombre = models.CharField(max_length=120, verbose_name="Nombre completo")
    correo = models.EmailField(verbose_name="Correo electrónico")
    asunto = models.CharField(max_length=160, verbose_name="Asunto")
    mensaje = models.TextField(verbose_name="Mensaje")
    fecha_envio = models.DateTimeField(auto_now_add=True)
    atendido = models.BooleanField(default=False, verbose_name="Atendido")

    class Meta:
        ordering = ["-fecha_envio"]
        verbose_name = "Mensaje de contacto"
        verbose_name_plural = "Mensajes de contacto"

    def __str__(self):
        return f"{self.nombre} - {self.asunto}"
