from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import Q
from .models import LugarTuristico, Artesano, MensajeContacto, ContenidoApartado
from .forms import LugarTuristicoForm, ArtesanoForm, MensajeContactoForm, ContenidoApartadoForm


def inicio(request):
    lugares_destacados = LugarTuristico.objects.filter(destacado=True)[:4]
    return render(
        request,
        "web/inicio.html",
        {
            "lugares_destacados": lugares_destacados,
            "seccion_activa": "inicio",
        },
    )


def tradiciones(request):
    extras = ContenidoApartado.objects.filter(apartado="tradiciones")
    return render(
        request,
        "web/tradiciones.html",
        {"seccion_activa": "tradiciones", "extras": extras},
    )


def textiles(request):
    extras = ContenidoApartado.objects.filter(apartado="textiles")
    return render(
        request,
        "web/textiles.html",
        {"seccion_activa": "textiles", "extras": extras},
    )


@login_required
def gastronomia(request):
    extras = ContenidoApartado.objects.filter(apartado="gastronomia")
    return render(
        request,
        "web/gastronomia.html",
        {"seccion_activa": "gastronomia", "extras": extras},
    )


@login_required
def artesanias(request):
    ceramica = ContenidoApartado.objects.filter(apartado="artesanias", subcategoria__iexact="ceramica")
    figuras = ContenidoApartado.objects.filter(apartado="artesanias", subcategoria__iexact="figuras")
    accesorios = ContenidoApartado.objects.filter(apartado="artesanias", subcategoria__iexact="accesorios")
    cesteria = ContenidoApartado.objects.filter(apartado="artesanias", subcategoria__iexact="cesteria")
    otras = ContenidoApartado.objects.filter(apartado="artesanias").exclude(
        subcategoria__in=["ceramica", "figuras", "accesorios", "cesteria", "Cerámica", "Figuras", "Accesorios", "Cestería"]
    )
    return render(
        request,
        "web/artesanias.html",
        {
            "seccion_activa": "artesanias",
            "ceramica": ceramica,
            "figuras": figuras,
            "accesorios": accesorios,
            "cesteria": cesteria,
            "otras": otras,
        },
    )


def ubicacion(request):
    lugares = LugarTuristico.objects.all()
    fichas = ContenidoApartado.objects.all()
    return render(
        request,
        "web/ubicacion.html",
        {
            "seccion_activa": "ubicacion",
            "lugares": lugares,
            "fichas": fichas,
        },
    )
   
def turismo(request):
    query = request.GET.get("q", "").strip()
    categoria = request.GET.get("categoria", "").strip()

    lugares = LugarTuristico.objects.all()
    if query:
        lugares = lugares.filter(
            Q(nombre__icontains=query)
            | Q(descripcion__icontains=query)
            | Q(ubicacion__icontains=query)
        )
    if categoria:
        lugares = lugares.filter(categoria=categoria)

    return render(
        request,
        "web/turismo.html",
        {
            "lugares": lugares,
            "query": query,
            "categoria_actual": categoria,
            "categorias": LugarTuristico.CATEGORIAS,
            "seccion_activa": "turismo",
        },
    )


@login_required
@permission_required("web.add_lugarturistico", raise_exception=True)
def lugar_crear(request):
    if request.method == "POST":
        form = LugarTuristicoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Lugar turístico agregado correctamente.")
            return redirect("admin_panel")
    else:
        form = LugarTuristicoForm()
    return render(
        request,
        "web/lugar_form.html",
        {"form": form, "titulo": "Agregar Lugar Turístico", "seccion_activa": "admin_panel"},
    )


@login_required
@permission_required("web.change_lugarturistico", raise_exception=True)
def lugar_editar(request, pk):
    lugar = get_object_or_404(LugarTuristico, pk=pk)
    if request.method == "POST":
        form = LugarTuristicoForm(request.POST, request.FILES, instance=lugar)
        if form.is_valid():
            form.save()
            messages.success(request, "Lugar turístico actualizado correctamente.")
            return redirect("admin_panel")
    else:
        form = LugarTuristicoForm(instance=lugar)
    return render(
        request,
        "web/lugar_form.html",
        {"form": form, "titulo": f"Editar: {lugar.nombre}", "seccion_activa": "admin_panel"},
    )


@login_required
@permission_required("web.delete_lugarturistico", raise_exception=True)
def lugar_eliminar(request, pk):
    lugar = get_object_or_404(LugarTuristico, pk=pk)
    if request.method == "POST":
        lugar.delete()
        messages.success(request, "Lugar turístico eliminado.")
        return redirect("admin_panel")
    return render(
        request,
        "web/lugar_confirmar_eliminar.html",
        {"lugar": lugar, "seccion_activa": "admin_panel"},
    )


@login_required
def admin_panel(request):
    if request.method == "POST":
        lugar_id = request.POST.get("lugar_id")
        nueva_categoria = request.POST.get("categoria")
        if lugar_id and nueva_categoria:
            lugar = get_object_or_404(LugarTuristico, pk=lugar_id)
            lugar.categoria = nueva_categoria
            lugar.save()
            messages.success(request, f"Categoría actualizada para {lugar.nombre}.")
            return redirect("admin_panel")

    apartado_filtro = request.GET.get("apartado", "").strip()
    lugares = LugarTuristico.objects.all()
    contenidos = ContenidoApartado.objects.all()
    if apartado_filtro:
        contenidos = contenidos.filter(apartado=apartado_filtro)
    lista_artesanos = Artesano.objects.all()

    return render(
        request,
        "web/admin_panel.html",
        {
            "seccion_activa": "admin_panel",
            "lugares": lugares,
            "categorias": LugarTuristico.CATEGORIAS,
            "contenidos": contenidos,
            "apartados": ContenidoApartado.APARTADOS,
            "apartado_filtro": apartado_filtro,
            "artesanos": lista_artesanos,
        },
    )


@login_required
def contenido_crear(request):
    if request.method == "POST":
        form = ContenidoApartadoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro agregado correctamente al apartado.")
            return redirect("admin_panel")
    else:
        form = ContenidoApartadoForm()
    return render(
        request,
        "web/contenido_form.html",
        {"form": form, "titulo": "Agregar Registro de Apartado", "seccion_activa": "admin_panel"},
    )


@login_required
def contenido_editar(request, pk):
    registro = get_object_or_404(ContenidoApartado, pk=pk)
    if request.method == "POST":
        form = ContenidoApartadoForm(request.POST, request.FILES, instance=registro)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro actualizado correctamente.")
            return redirect("admin_panel")
    else:
        form = ContenidoApartadoForm(instance=registro)
    return render(
        request,
        "web/contenido_form.html",
        {"form": form, "titulo": f"Editar: {registro.titulo}", "seccion_activa": "admin_panel"},
    )


@login_required
def contenido_eliminar(request, pk):
    registro = get_object_or_404(ContenidoApartado, pk=pk)
    if request.method == "POST":
        registro.delete()
        messages.success(request, "Registro eliminado del apartado.")
    return redirect("admin_panel")


def artesanos(request):
    if request.method == "POST":
        form = ArtesanoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "¡Artesano registrado y guardado correctamente!")
            return redirect("artesanos")
    else:
        form = ArtesanoForm()

    lista_artesanos = Artesano.objects.all()
    extras = ContenidoApartado.objects.filter(apartado="artesanos")
    return render(
        request,
        "web/artesanos.html",
        {
            "form": form,
            "artesanos": lista_artesanos,
            "extras": extras,
            "seccion_activa": "artesanos",
        },
    )


@login_required
def artesano_eliminar(request, pk):
    artesano = get_object_or_404(Artesano, pk=pk)
    if request.method == "POST":
        artesano.delete()
        messages.success(request, "Registro de artesano eliminado.")
    return redirect("admin_panel")


def contacto(request):
    if request.method == "POST":
        form = MensajeContactoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "¡Mensaje enviado y guardado correctamente!")
            return redirect("contacto")
    else:
        form = MensajeContactoForm()

    mensajes_recientes = MensajeContacto.objects.all()[:6]
    return render(
        request,
        "web/contacto.html",
        {
            "form": form,
            "mensajes_recientes": mensajes_recientes,
            "seccion_activa": "contacto",
        },
    )
