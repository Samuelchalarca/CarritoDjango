from django import forms
from django.core.validators import RegexValidator
from .models import Usuario, Producto

# Validaciones con expresiones regulares de seguridad
username_validator = RegexValidator(
    regex=r'^[a-zA-Z0-9_]{4,20}$',
    message="El usuario solo puede contener letras, números y guiones bajos (entre 4 y 20 caracteres)."
)

password_validator = RegexValidator(
    regex=r'^[a-zA-Z0-9@#$.%*?&!_-]{6,30}$',
    message="La contraseña solo puede contener caracteres alfanuméricos y caracteres seguros (@#$.%*?&!_-)."
)

safe_text_validator = RegexValidator(
    regex=r'^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑ\s,.-]*$',
    message="Evite usar caracteres especiales que puedan representar riesgos de seguridad."
)
