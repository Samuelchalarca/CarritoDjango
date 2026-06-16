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

class UsuarioRegistroForm(forms.ModelForm):
    username = forms.CharField(validators=[username_validator], widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(validators=[password_validator], widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    telefono = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    rol = forms.ChoiceField(choices=Usuario.ROLES, widget=forms.Select(attrs={'class': 'form-control'}))

    class Meta:
        model = Usuario
        fields = ['username', 'email', 'password', 'rol', 'telefono']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user

class UsuarioLoginForm(forms.Form):
    username = forms.CharField(validators=[username_validator], widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Usuario'}))
    password = forms.CharField(validators=[password_validator], widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Contraseña'}))

class ProductoForm(forms.ModelForm):
    nombre = forms.CharField(validators=[safe_text_validator], widget=forms.TextInput(attrs={'class': 'form-control'}))
    categoria = forms.CharField(validators=[safe_text_validator], widget=forms.TextInput(attrs={'class': 'form-control'}))
    precio = forms.DecimalField(min_value=0.01, widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}))
    stock = forms.IntegerField(min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    descripcion = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3}))

    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'stock', 'categoria']
