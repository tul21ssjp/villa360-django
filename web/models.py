from urllib.parse import quote_plus
from django.db import models


class LugarTuristico(models.Model):
    CATEGORIAS = [
        ("natural", "Atractivo Natural"),
        ("cultural", "Patrimonio Cultural"),
        ("historico", "Sitio Histórico"),
        ("gastronomico", "Ruta Gastronómica"),
    ]

    nombre = models.CharField(max_length=150, verbose_name="Nombre del lugar")
    categoria = models.CharField(
        max_length=30,
        choices=CATEGORIAS,
        default="cultural",
        verbose_name="Categoría",
    )
    ubicacion = models.CharField(
        max_length=200,
        default="Villa de Allende, Estado de México",
        verbose_name="Ubicación",
    )
    enlace_maps = models.URLField(
        blank=True,
        default="",
        verbose_name="Enlace de Google Maps",
    )
    descripcion = models.TextField(verbose_name="Descripción")
    imagen_estatica = models.CharField(
        max_length=120,
        blank=True,
        default="",
        verbose_name="Imagen en static/web/img/ (opcional)",
    )
    imagen_subida = models.ImageField(
        upload_to="lugares/",
        blank=True,
        null=True,
        verbose_name="Fotografía (opcional)",
    )
    destacado = models.BooleanField(default=True, verbose_name="Lugar destacado")
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Lugar Turístico"
        verbose_name_plural = "Lugares Turísticos"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre

    @property
    def maps_url(self):
        if self.enlace_maps:
            return self.enlace_maps
        q = quote_plus(f"{self.nombre}, {self.ubicacion}")
        return f"https://www.google.com/maps/search/?api=1&query={q}"


class Artesano(models.Model):
    PRODUCTOS = [
        ("Rebozos", "Rebozos"),
        ("Textiles", "Textiles y Bordados"),
        ("Gastronomía", "Gastronomía Tradicional"),
        ("Cerámica", "Cerámica"),
        ("Accesorios", "Accesorios"),
        ("Cestería", "Cestería"),
    ]

    nombre = models.CharField(max_length=150, verbose_name="Nombre completo")
    telefono = models.CharField(max_length=10, verbose_name="Teléfono (10 dígitos)")
    comunidad = models.CharField(max_length=150, verbose_name="Comunidad")
    producto = models.CharField(
        max_length=50,
        choices=PRODUCTOS,
        verbose_name="Especialidad / Producto",
    )
    correo = models.EmailField(verbose_name="Correo electrónico")
    comentario = models.TextField(verbose_name="Descripción de su trabajo")
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Artesano"
        verbose_name_plural = "Artesanos"
        ordering = ["-fecha_registro"]

    def __str__(self):
        return f"{self.nombre} - {self.producto}"


class MensajeContacto(models.Model):
    nombre = models.CharField(max_length=150, verbose_name="Nombre completo")
    telefono = models.CharField(max_length=10, verbose_name="Teléfono (10 dígitos)")
    correo = models.EmailField(verbose_name="Correo electrónico")
    mensaje = models.TextField(verbose_name="Mensaje")
    fecha_envio = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Mensaje de Contacto"
        verbose_name_plural = "Mensajes de Contacto"
        ordering = ["-fecha_envio"]

    def __str__(self):
        return f"{self.nombre} ({self.correo})"


class ContenidoApartado(models.Model):
    APARTADOS = [
        ("tradiciones", "Tradiciones"),
        ("textiles", "Textiles"),
        ("gastronomia", "Gastronomía"),
        ("artesanias", "Artesanías"),
        ("artesanos", "Artesanos"),
    ]

    apartado = models.CharField(
        max_length=30,
        choices=APARTADOS,
        default="tradiciones",
        verbose_name="Apartado",
    )
    subcategoria = models.CharField(
        max_length=60,
        blank=True,
        default="",
        verbose_name="Subsección / Comunidad (ceramica, figuras, accesorios, cesteria, etc.)",
    )
    titulo = models.CharField(max_length=150, verbose_name="Título o nombre")
    descripcion = models.TextField(verbose_name="Descripción")
    enlace_maps = models.URLField(
        blank=True,
        default="",
        verbose_name="Enlace de Google Maps",
    )
    imagen_estatica = models.CharField(
        max_length=120,
        blank=True,
        default="",
        verbose_name="Imagen en static/web/img/ (opcional)",
    )
    imagen_subida = models.ImageField(
        upload_to="apartados/",
        blank=True,
        null=True,
        verbose_name="Fotografía (opcional)",
    )
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Contenido de Apartado"
        verbose_name_plural = "Contenidos de Apartados"
        ordering = ["apartado", "id"]

    def __str__(self):
        return f"[{self.get_apartado_display()}] {self.titulo}"

    @property
    def maps_url(self):
        if self.enlace_maps:
            return self.enlace_maps
        extra = f", {self.subcategoria}" if self.subcategoria else ""
        q = quote_plus(f"{self.titulo}{extra}, Villa de Allende, Estado de México")
        return f"https://www.google.com/maps/search/?api=1&query={q}"
