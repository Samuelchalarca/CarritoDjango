from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Producto, Usuario
from .forms import UsuarioRegistroForm, UsuarioLoginForm, ProductoForm
from .decorators import role_required

def home(request):
    return render(request, "website/home.html")

def login_usuario(request):
    if request.user.is_authenticated:
        return redirect('producto_list')
    
    if request.method == "POST":
        form = UsuarioLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"¡Bienvenido de nuevo, {user.username}!")
                return redirect('producto_list')
            else:
                messages.error(request, "Usuario o contraseña incorrectos.")
        else:
            messages.error(request, "Datos de inicio de sesión no válidos.")
    else:
        form = UsuarioLoginForm()
    
    return render(request, "website/login.html", {"form": form})

def logout_usuario(request):
    logout(request)
    messages.info(request, "Sesión cerrada correctamente.")
    return redirect('home')

def registro_usuario(request):
    if request.method == "POST":
        form = UsuarioRegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f"Usuario {user.username} registrado con éxito.")
            return redirect('login')
        else:
            messages.error(request, "Error en el registro. Verifique los datos.")
    else:
        form = UsuarioRegistroForm()
    
    return render(request, "website/registro.html", {"form": form})

@login_required
def producto_list(request):
    productos = Producto.objects.all()
    return render(request, "website/producto_list.html", {"productos": productos})

@login_required
@role_required('admin', 'empleado')
def producto_crear(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save()
            messages.success(request, f"Producto '{producto.nombre}' creado con éxito.")
            return redirect('producto_list')
        else:
            messages.error(request, "Error al crear el producto.")
    else:
        form = ProductoForm()
    return render(request, "website/producto_form.html", {"form": form, "titulo": "Crear Producto"})

@login_required
@role_required('admin', 'empleado')
def producto_editar(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == "POST":
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, f"Producto '{producto.nombre}' actualizado.")
            return redirect('producto_list')
        else:
            messages.error(request, "Error al actualizar el producto.")
    else:
        form = ProductoForm(instance=producto)
    return render(request, "website/producto_form.html", {"form": form, "titulo": "Editar Producto"})

@login_required
@role_required('admin')
def producto_eliminar(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == "POST":
        nombre = producto.nombre
        producto.delete()
        messages.success(request, f"Producto '{nombre}' eliminado.")
        return redirect('producto_list')
    return render(request, "website/producto_confirm_delete.html", {"producto": producto})
