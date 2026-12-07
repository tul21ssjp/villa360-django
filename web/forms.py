from django import forms
from .models import LugarTuristico, Artesano, MensajeContacto, ContenidoApartado


class LugarTuristicoForm(forms.ModelForm):
    class Meta:
        model = LugarTuristico
        fields = [
            "nombre",
            "categoria",
            "ubicacion",
            "descripcion",
            "imagen_estatica",
            "imagen_subida",
            "destacado",
            "enlace_maps",
        ]
        widgets = {
            "descripcion": forms.Textarea(attrs={"rows": 4}),
        }


class ArtesanoForm(forms.ModelForm):
    class Meta:
        model = Artesano
        fields = ["nombre", "telefono", "comunidad", "producto", "correo", "comentario"]
        widgets = {
            "comentario": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get("nombre", "").strip()
        if len(nombre.split()) < 2:
            raise forms.ValidationError("Escribe tu nombre completo y al menos un apellido.")
        return nombre

    def clean_telefono(self):
        tel = self.cleaned_data.get("telefono", "").strip()
        if not tel.isdigit() or len(tel) != 10:
            raise forms.ValidationError("El teléfono debe tener exactamente 10 dígitos.")
        return tel


class MensajeContactoForm(forms.ModelForm):
    class Meta:
        model = MensajeContacto
        fields = ["nombre", "telefono", "correo", "mensaje"]
        widgets = {
            "mensaje": forms.Textarea(attrs={"rows": 4}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get("nombre", "").strip()
        if len(nombre.split()) < 2:
            raise forms.ValidationError("Escribe tu nombre completo y al menos un apellido.")
        return nombre

    def clean_telefono(self):
        tel = self.cleaned_data.get("telefono", "").strip()
        if not tel.isdigit() or len(tel) != 10:
            raise forms.ValidationError("El teléfono debe tener exactamente 10 dígitos.")
        return tel


class ContenidoApartadoForm(forms.ModelForm):
    class Meta:
        model = ContenidoApartado
        fields = [
            "apartado",
            "subcategoria",
            "titulo",
            "descripcion",
            "imagen_estatica",
            "imagen_subida",
            "enlace_maps",
        ]
        widgets = {
            "descripcion": forms.Textarea(attrs={"rows": 4}),
        }
