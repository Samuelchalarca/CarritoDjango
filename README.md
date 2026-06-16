# Django CRM - Sistema de Gestión de Inventario

Este proyecto consiste en un sistema de información para la gestión de inventario estructurado bajo el paradigma de **Programación Orientada a Objetos (POO)** y siguiendo las mejores prácticas de codificación limpia en Python y Django.

## 🚀 Características Clave

1. **Autenticación con Roles**:
   - Soporte para tres roles definidos: **Administrador**, **Empleado** y **Cliente**.
   - Control de acceso estricto mediante decoradores personalizados en [website/decorators.py](file:///c:/Users/Aprendiz/BD/inventario_django/dcrm/website/decorators.py).

2. **Navegación SPA (Single Page Application)**:
   - Enrutador asíncrono implementado en Vanilla Javascript [spa.js](file:///c:/Users/Aprendiz/BD/inventario_django/dcrm/website/static/js/spa.js) que intercepta peticiones evitando la recarga total del navegador.
   - Redirecciones y envío de formularios dinámicos.

3. **Bootstrap Local**:
   - Integrado de forma local bajo el directorio [website/static](file:///c:/Users/Aprendiz/BD/inventario_django/dcrm/website/static/) sin dependencias de CDNs externas.

4. **4 Capas de Seguridad**:
   - **Frontend**: Validación de tipo de datos HTML5.
   - **Formularios**: Expresiones regulares de seguridad (`RegexValidator`) aplicadas en [forms.py](file:///c:/Users/Aprendiz/BD/inventario_django/dcrm/website/forms.py) para limpiar credenciales de caracteres especiales de riesgo.
   - **Controladores**: Decoradores de autenticación y rol.
   - **Base de Datos**: Sentencias parametrizadas a través de Django ORM.

## 📐 Arquitectura del Proyecto

Los diagramas de arquitectura (C1 a C4) están descritos en formato PlantUML en el archivo [uml_diagrams.puml](file:///c:/Users/Aprendiz/BD/inventario_django/uml_diagrams.puml).

## 🛠️ Instalación y Ejecución

1. Clonar el repositorio y activar el entorno virtual.
2. Instalar las dependencias listadas en [requerimeintos.txt](file:///c:/Users/Aprendiz/BD/inventario_django/requerimeintos.txt):
   ```bash
   pip install -r requerimeintos.txt
   ```
3. Ejecutar las migraciones e iniciar el servidor:
   ```bash
   python manage.py makemigrations website
   python manage.py migrate
   python manage.py runserver
   ```
