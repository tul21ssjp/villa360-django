from django import forms
from .models import Lugar, MensajeContacto


class ContactoForm(forms.ModelForm):
    class Meta:
        model = MensajeContacto
        fields = ["nombre", "correo", "asunto", "mensaje"]
        widgets = {
            "nombre": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej. Ana María López",
                    "required": True,
                }
            ),
            "correo": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "correo@ejemplo.com",
                    "required": True,
                }
            ),
            "asunto": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Información turística, artesanías, visita...",
                    "required": True,
                }
            ),
            "mensaje": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Escribe tu mensaje o consulta sobre Villa 360...",
                    "required": True,
                }
            ),
        }
        labels = {
            "nombre": "Nombre completo *",
            "correo": "Correo electrónico *",
            "asunto": "Asunto *",
            "mensaje": "Mensaje *",
        }

    def clean_nombre(self):
        nombre = (self.cleaned_data.get("nombre") or "").strip()
        if len(nombre) < 2:
            raise forms.ValidationError("Por favor ingresa un nombre válido de al menos 2 caracteres.")
        return nombre

    def clean_asunto(self):
        asunto = (self.cleaned_data.get("asunto") or "").strip()
        if len(asunto) < 3:
            raise forms.ValidationError("El asunto debe tener al menos 3 caracteres.")
        return asunto

    def clean_mensaje(self):
        mensaje = (self.cleaned_data.get("mensaje") or "").strip()
        if len(mensaje) < 10:
            raise forms.ValidationError("El mensaje debe tener al menos 10 caracteres.")
        return mensaje


class LugarForm(forms.ModelForm):
    class Meta:
        model = Lugar
        fields = ["nombre", "categoria", "ubicacion", "descripcion", "imagen", "imagen_estatica", "destacado"]
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre del lugar"}),
            "categoria": forms.Select(attrs={"class": "form-select"}),
            "ubicacion": forms.TextInput(attrs={"class": "form-control", "placeholder": "Barrio, centro o comunidad"}),
            "descripcion": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "imagen": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "imagen_estatica": forms.TextInput(attrs={"class": "form-control"}),
            "destacado": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }
