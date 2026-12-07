from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Lugar, MensajeContacto
from .forms import ContactoForm, LugarForm


def obtener_lugares_contexto():
    """Obtiene los lugares desde la base de datos o devuelve la lista inicial de 5 lugares comunitarios."""
    lugares_db = list(Lugar.objects.all())
    if lugares_db:
        return lugares_db

    # Lista base de 5 lugares de la comunidad (Reto Villa 360)
    return [
        {
            "id": 1,
            "slug": "plaza-principal",
            "nombre": "Plaza principal",
            "categoria": "plazas",
            "get_categoria_display": "Plazas",
            "ubicacion": "Centro de la comunidad",
            "descripcion": "Espacio central de nuestra comunidad, punto de encuentro cultural, festivo y familiar.",
            "imagen_estatica": "web/img/plaza-principal.jpg",
        },
        {
            "id": 2,
            "slug": "mercado-municipal",
            "nombre": "Mercado municipal",
            "categoria": "mercados",
            "get_categoria_display": "Mercados",
            "ubicacion": "Zona centro",
            "descripcion": "Lugar de comercio y convivencia para las familias, con gastronomía local y productos tradicionales.",
            "imagen_estatica": "web/img/mercado-municipal.jpg",
        },
        {
            "id": 3,
            "slug": "unidad-deportiva",
            "nombre": "Unidad deportiva",
            "categoria": "unidades_deportivas",
            "get_categoria_display": "Unidades deportivas",
            "ubicacion": "Barrio deportivo",
            "descripcion": "Espacio destinado a actividades deportivas, recreación física y torneos comunitarios.",
            "imagen_estatica": "web/img/unidad-deportiva.jpg",
        },
        {
            "id": 4,
            "slug": "parque-y-espacios-naturales",
            "nombre": "Parque y mirador natural",
            "categoria": "parques",
            "get_categoria_display": "Parques",
            "ubicacion": "Zona boscosa",
            "descripcion": "Espacio recreativo y natural rodeado de áreas verdes, senderos y vistas panorámicas.",
            "imagen_estatica": "web/img/parque-natural.jpg",
        },
        {
            "id": 5,
            "slug": "biblioteca-y-sitio-historico",
            "nombre": "Biblioteca y sitio histórico",
            "categoria": "bibliotecas",
            "get_categoria_display": "Bibliotecas",
            "ubicacion": "Corazón histórico",
            "descripcion": "Espacio cultural, educativo y de memoria histórica abierto a estudiantes, vecinos y visitantes.",
            "imagen_estatica": "web/img/biblioteca-historica.jpg",
        },
    ]


def inicio(request):
    """Vista principal de Villa 360 con contenido dinámico, variables y condicionales."""
    lugares = obtener_lugares_contexto()

    context = {
        "titulo": "Bienvenidos a Villa 360 - Villa Victoria",
        "mensaje": "Conoce nuestra comunidad",
        "mostrar_mensaje": True,
        "lugares": lugares,
        "total_lugares": len(lugares),
    }
    return render(request, "web/inicio.html", context)


def lugares_lista(request):
    """Catálogo completo de lugares con buscador y filtro por categoría."""
    query = (request.GET.get("q") or "").strip()
    categoria = (request.GET.get("categoria") or "").strip()

    lugares_qs = Lugar.objects.all()

    if lugares_qs.exists():
        resultados = lugares_qs
        if query:
            resultados = resultados.filter(
                Q(nombre__icontains=query)
                | Q(descripcion__icontains=query)
                | Q(ubicacion__icontains=query)
                | Q(categoria__icontains=query)
            )
        if categoria:
            resultados = resultados.filter(categoria=categoria)
        lugares_filtrados = list(resultados)
    else:
        base_lugares = obtener_lugares_contexto()
        lugares_filtrados = []
        for item in base_lugares:
            texto = f"{item['nombre']} {item['descripcion']} {item['ubicacion']} {item['get_categoria_display']}".lower()
            coincide_q = (not query) or (query.lower() in texto)
            coincide_cat = (not categoria) or (item["categoria"] == categoria)
            if coincide_q and coincide_cat:
                lugares_filtrados.append(item)

    context = {
        "titulo": "Explorar lugares | Villa 360",
        "lugares": lugares_filtrados,
        "query": query,
        "categoria_seleccionada": categoria,
        "categorias": Lugar.CATEGORIAS,
        "total_resultados": len(lugares_filtrados),
    }
    return render(request, "web/lugares.html", context)


def lugar_detalle(request, slug):
    """Detalle individual de un lugar."""
    lugar_obj = Lugar.objects.filter(slug=slug).first()
    if lugar_obj:
        return render(request, "web/lugar_detalle.html", {"lugar": lugar_obj, "es_modelo": True})

    for item in obtener_lugares_contexto():
        if item["slug"] == slug:
            return render(request, "web/lugar_detalle.html", {"lugar": item, "es_modelo": False})

    messages.warning(request, "El lugar solicitado no fue encontrado; te mostramos el catálogo disponible.")
    return redirect("web:lugares")


def lugar_crear(request):
    """Operación CRUD: Crear un nuevo lugar."""
    if request.method == "POST":
        form = LugarForm(request.POST, request.FILES)
        if form.is_valid():
            lugar = form.save()
            messages.success(request, f"Lugar '{lugar.nombre}' registrado correctamente en Villa 360.")
            return redirect("web:lugares")
        messages.error(request, "Revisa los campos del formulario para registrar el lugar.")
    else:
        form = LugarForm()

    return render(request, "web/lugar_form.html", {"form": form, "accion": "Registrar nuevo lugar"})


def lugar_editar(request, slug):
    """Operación CRUD: Editar un lugar existente."""
    lugar = get_object_or_404(Lugar, slug=slug)
    if request.method == "POST":
        form = LugarForm(request.POST, request.FILES, instance=lugar)
        if form.is_valid():
            form.save()
            messages.success(request, f"Lugar '{lugar.nombre}' actualizado correctamente.")
            return redirect("web:lugares")
        messages.error(request, "Corrige los errores antes de guardar los cambios.")
    else:
        form = LugarForm(instance=lugar)

    return render(request, "web/lugar_form.html", {"form": form, "accion": f"Editar: {lugar.nombre}", "lugar": lugar})


def lugar_eliminar(request, slug):
    """Operación CRUD: Eliminar un lugar."""
    lugar = get_object_or_404(Lugar, slug=slug)
    if request.method == "POST":
        nombre_eliminado = lugar.nombre
        lugar.delete()
        messages.success(request, f"El lugar '{nombre_eliminado}' fue eliminado.")
        return redirect("web:lugares")

    return render(request, "web/lugar_confirmar_eliminar.html", {"lugar": lugar})


def contacto(request):
    """Vista de contacto con validación de formulario y mensajes claros de éxito/error."""
    if request.method == "POST":
        form = ContactoForm(request.POST)
        if form.is_valid():
            registro = form.save()
            messages.success(
                request,
                f"¡Gracias, {registro.nombre}! Tu mensaje sobre '{registro.asunto}' fue enviado y validado correctamente."
            )
            return redirect("web:contacto")
        else:
            messages.error(
                request,
                "Por favor revisa los campos del formulario: hay información faltante o con formato inválido."
            )
    else:
        form = ContactoForm()

    context = {
        "titulo": "Contacto | Villa 360",
        "form": form,
    }
    return render(request, "web/contacto.html", context)
