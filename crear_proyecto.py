import os
import zipfile

# 1. DEFINICIÓN DE LA ESTRUCTURA Y CONTENIDO DE LOS ARCHIVOS
estructura = {
    # Archivos principales de la raíz
    "mi_proyecto/manage.py": """#!/usr/bin/env python
import os
import sys

def main():
    \"\"\"Enrutador de comandos de Django en la terminal.\"\"\"
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mi_proyecto.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("No se pudo importar Django.") from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
""",

    # CONFIGURACIÓN GENERAL
    "mi_proyecto/mi_proyecto/settings.py": """import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-clave-educativa-para-exposicion-ia'
DEBUG = True
ALLOWED_HOSTS = []

# Aplicaciones del proyecto (Incluye el sistema de autenticación de Django y nuestra app)
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth', 
    'django.contrib.contenttypes',
    'django.contrib.sessions', 
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'app_ia', 
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware', 
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware', 
    'django.contrib.auth.middleware.AuthenticationMiddleware', 
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'mi_proyecto.urls'

# Configuración de las plantillas HTML
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'], 
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth', 
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'mi_proyecto.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [] 
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

# Sistema de redirecciones automáticas del Login/Logout
LOGIN_URL = 'login' 
LOGIN_REDIRECT_URL = 'dashboard' 
LOGOUT_REDIRECT_URL = 'landing'
""",

    "mi_proyecto/mi_proyecto/urls.py": """from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_ia.urls')), 
]
""",

    "mi_proyecto/mi_proyecto/__init__.py": "",

    # APLICACIÓN DE INTELIGENCIA ARTIFICIAL (BACKEND)
    "mi_proyecto/app_ia/__init__.py": "",
    
    "mi_proyecto/app_ia/models.py": """from django.db import models
# Tabla 'auth_user' provista por Django maneja el login de forma nativa.
""",

    "mi_proyecto/app_ia/apps.py": """from django.apps import AppConfig
class AppIaConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app_ia'
""",

    "mi_proyecto/app_ia/urls.py": """from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_view, name='landing'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
]
""",

    "mi_proyecto/app_ia/views.py": """from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def landing_view(request):
    return render(request, 'landing.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        usuario = request.POST.get('username')
        clave = request.POST.get('password')
        user = authenticate(request, username=usuario, password=clave)
        
        if user is not None:
            login(request, user) 
            return redirect('dashboard') 
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
            
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('landing')

@login_required
def dashboard_view(request):
    tipos_redes = [
        {
            'nombre': 'Redes Neuronales Convolucionales (CNN)',
            'uso': 'Procesamiento de imágenes, visión artificial y reconocimiento de rostros.',
            'icono': '🧠📸'
        },
        {
            'nombre': 'Redes Neuronales Recurrentes (RNN)',
            'uso': 'Procesamiento de lenguaje natural, traducción de textos y análisis de series temporales.',
            'icono': '🗣️⏳'
        },
        {
            'nombre': 'Transformers',
            'uso': 'Modelos masivos de lenguaje (como GPT). Procesan textos analizando el contexto completo.',
            'icono': '⚡🤖'
        }
    ]
    return render(request, 'dashboard.html', {'redes': tipos_redes})
""",

    # CAPA FRONTEND (TEMPLATES)
    "mi_proyecto/templates/base.html": """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Plataforma IA Educativa</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        .btn-glow:hover {
            box-shadow: 0 0 15px rgba(6, 182, 212, 0.7);
            transform: translateY(-2px);
            transition: all 0.3s ease;
        }
    </style>
</head>
<body class="bg-slate-900 text-slate-100 flex flex-col min-h-screen font-sans">
    <nav class="bg-slate-950 border-b border-cyan-500/20 px-6 py-4 sticky top-0 z-50">
        <div class="max-w-7xl mx-auto flex justify-between items-center">
            <a href="{% url 'landing' %}" class="text-xl font-bold tracking-wider text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-purple-500">CORE_IA</a>
            <div class="flex items-center space-x-4">
                <a href="{% url 'landing' %}" class="text-sm text-slate-300 hover:text-cyan-400 transition">Inicio</a>
                {% if user.is_authenticated %}
                    <a href="{% url 'dashboard' %}" class="text-sm text-slate-300 hover:text-purple-400 transition">Panel Privado</a>
                    <a href="{% url 'logout' %}" class="bg-red-500/20 border border-red-500 text-red-300 text-xs px-3 py-1.5 rounded hover:bg-red-500 hover:text-white transition">Cerrar Sesión</a>
                {% else %}
                    <a href="{% url 'login' %}" class="bg-gradient-to-r from-cyan-500 to-blue-600 text-white text-sm px-4 py-2 rounded-lg btn-glow font-medium">Ingresar</a>
                {% endif %}
            </div>
        </div>
    </nav>
    <main class="flex-grow">{% block content %}{% endblock %}</main>
    <footer class="bg-slate-950 border-t border-slate-800 py-6 text-center text-sm text-slate-500">
        <p>&copy; 2026 Proyecto Educativo Full Stack - Inteligencia Artificial & Redes Neuronales</p>
    </footer>
</body>
</html>""",

    "mi_proyecto/templates/landing.html": """{% extends 'base.html' %}
{% block content %}
<section class="relative bg-gradient-to-b from-slate-950 to-slate-900 py-24 px-6 text-center">
    <div class="relative max-w-3xl mx-auto">
        <span class="text-xs font-semibold tracking-widest text-cyan-400 uppercase bg-cyan-400/10 px-3 py-1 rounded-full">Proyecto Web Educativo</span>
        <h1 class="text-4xl md:text-6xl font-extrabold text-white mt-6 mb-4">Explorando la <span class="text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-purple-500">Inteligencia Artificial</span></h1>
        <p class="text-slate-400 mb-8 max-w-xl mx-auto">Una inmersión profunda al funcionamiento de las Redes Neuronales Artificiales.</p>
        <div>
            {% if user.is_authenticated %}
                <a href="{% url 'dashboard' %}" class="bg-purple-600 text-white px-6 py-3 rounded-lg font-medium btn-glow">Ir al Panel de Estudio</a>
            {% else %}
                <a href="{% url 'login' %}" class="bg-cyan-500 text-slate-950 px-6 py-3 rounded-lg font-bold btn-glow">Iniciar Módulo de Aprendizaje</a>
            {% endif %}
        </div>
    </div>
</section>
{% endblock %}""",

    "mi_proyecto/templates/login.html": """{% extends 'base.html' %}
{% block content %}
<div class="max-w-md mx-auto my-16 px-6">
    <div class="bg-slate-950 p-8 rounded-2xl border border-slate-800 shadow-xl">
        <h2 class="text-2xl font-bold text-white text-center mb-6">Iniciar Sesión</h2>
        {% if messages %}
            {% for message in messages %}
                <div class="bg-red-500/10 border border-red-500 text-red-400 text-xs p-3 rounded-lg mb-4 text-center">{{ message }}</div>
            {% endfor %}
        {% endif %}
        <form method="POST" class="space-y-4">
            {% csrf_token %}
            <div>
                <label class="block text-xs font-semibold text-slate-400 uppercase mb-1">Nombre de Usuario</label>
                <input type="text" name="username" required placeholder="Ej: estudiante" class="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2.5 text-sm text-white focus:outline-none focus:border-cyan-500">
            </div>
            <div>
                <label class="block text-xs font-semibold text-slate-400 uppercase mb-1">Contraseña</label>
                <input type="password" name="password" required placeholder="••••••••" class="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2.5 text-sm text-white focus:outline-none focus:border-cyan-500">
            </div>
            <button type="submit" class="w-full bg-gradient-to-r from-cyan-500 to-purple-600 text-white font-bold py-3 rounded-lg text-sm btn-glow mt-2">Autenticar</button>
        </form>
    </div>
</div>
{% endblock %}""",

    "mi_proyecto/templates/dashboard.html": """{% extends 'base.html' %}
{% block content %}
<div class="max-w-6xl mx-auto px-6 py-12">
    <div class="border-b border-slate-800 pb-6 mb-10">
        <h1 class="text-3xl font-extrabold text-white">Panel Científico de Inteligencia Artificial</h1>
        <p class="text-xs text-slate-400 mt-2">Usuario: <span class="text-cyan-400">{{ user.username }}</span></p>
    </div>

    <section class="mb-12">
        <h2 class="text-xl font-bold text-white mb-6"><span class="text-cyan-400">01.</span> Definición de IA por Autores</h2>
        <div class="grid md:grid-cols-3 gap-6">
            <div class="bg-slate-950 p-6 rounded-xl border border-slate-800"><p class="text-slate-300 italic text-sm mb-4">"Ciencia e ingeniería de hacer máquinas inteligentes..."</p><h4 class="text-white font-bold text-sm">John McCarthy (1956)</h4></div>
            <div class="bg-slate-950 p-6 rounded-xl border border-slate-800"><p class="text-slate-300 italic text-sm mb-4">"El estudio de las facultades mentales mediante modelos computacionales."</p><h4 class="text-white font-bold text-sm">Eugene Charniak (1985)</h4></div>
            <div class="bg-slate-950 p-6 rounded-xl border border-slate-800"><p class="text-slate-300 italic text-sm mb-4">"Sistemas que actúan racionalmente para alcanzar el mejor resultado esperado."</p><h4 class="text-white font-bold text-sm">Russell & Norvig</h4></div>
        </div>
    </section>

    <section class="grid md:grid-cols-3 gap-8 items-start">
        <div>
            <h2 class="text-xl font-bold text-white"><span class="text-purple-400">02.</span> Redes Neuronales Artificiales</h2>
            <p class="text-sm text-slate-400 mt-2 leading-relaxed">Modelos inspirados en la estructura biológica del cerebro, compuestos por nodos (neuronas) en capas que procesan información para aprender patrones.</p>
        </div>
        <div class="md:col-span-2 space-y-4">
            <h3 class="text-sm font-semibold uppercase text-slate-400 tracking-wider">Clasificación y Tipos</h3>
            {% for red in redes %}
            <div class="bg-slate-950 p-5 rounded-xl border border-slate-800 flex gap-4">
                <div class="text-2xl">{{ red.icono }}</div>
                <div>
                    <h4 class="text-white font-bold">{{ red.nombre }}</h4>
                    <p class="text-xs text-slate-400">{{ red.uso }}</p>
                </div>
            </div>
            {% endfor %}
        </div>
    </section>
</div>
{% endblock %}""",
    
    # Archivos estáticos vacíos por estructura (Tailwind se procesa por CDN en el base.html)
    "mi_proyecto/static/css/estilos.css": "/* Estilos personalizados adicionales */"
}

# 2. PROCESO DE CREACIÓN DE CARPETAS Y ESCRITURA
print("🏗️ Creando estructura de archivos del proyecto...")
for ruta, contenido in estructura.items():
    directorio = os.path.dirname(ruta)
    if directorio and not os.path.exists(directorio):
        os.makedirs(directorio)
    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write(contenido)

# 3. COMPRESIÓN DE LA CARPETA EN UN ARCHIVO .ZIP
nombre_zip = "mi_proyecto_ia.zip"
print(f"📦 Comprimiendo el proyecto en '{nombre_zip}'...")

with zipfile.ZipFile(nombre_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for raiz, carpetas, archivos in os.walk("mi_proyecto"):
        for archivo in archivos:
            ruta_completa = os.path.join(raiz, archivo)
            # Guarda el archivo dentro del zip manteniendo la estructura relativa
            ruta_relativa = os.path.relpath(ruta_completa, os.path.dirname("mi_proyecto"))
            zipf.write(ruta_completa, ruta_relativa)

print(f"✅ ¡Todo listo! Se ha generado la carpeta 'mi_proyecto' y el archivo comprimido '{nombre_zip}'.")