"""
==============================================================================
ARCHIVO: views.py (Las Vistas del Sistema)
==============================================================================
EXPLICACIÓN PARA EL ALUMNO:
Las vistas son funciones en Python que actúan como el "cerebro" de cada página.
Cuando un usuario visita una URL, Django llama a la función correspondiente aquí.
Esta función procesa la lógica (seguridad, datos) y decide qué pantalla mostrar.
==============================================================================
"""

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def landing_view(request):
    """
    VISTA PÚBLICA: Landing Page.
    Cualquier persona en internet puede ver esta página sin registrarse.
    """
    return render(request, 'landing.html')


def login_view(request):
    """
    VISTA DE AUTENTICACIÓN: Controla el acceso de los usuarios.
    Maneja dos momentos clave del protocolo HTTP:
    1. GET: Cuando el usuario entra a la página y ve el formulario vacío.
    2. POST: Cuando el usuario escribe sus datos y presiona "Autenticar".
    """
    # SEGURIDAD: Si el usuario ya inició sesión antes, lo mandamos directo al panel privado
    if request.user.is_authenticated:
        return redirect('dashboard')

    # Si el usuario envió el formulario (Método POST)
    if request.method == 'POST':
        # CAPTURA DE DATOS: Tomamos lo que la persona escribió en las cajas de texto del HTML
        usuario = request.POST.get('username')
        clave = request.POST.get('password')
        
        # AUTENTICACIÓN: Django busca en la base de datos si el usuario existe y si la clave coincide
        user = authenticate(request, username=usuario, password=clave)
        
        if user is not None:
            # SESIÓN: Si los datos son válidos, Django crea una cookie de sesión para recordar al usuario
            login(request, user) 
            return redirect('dashboard') # Redirección automática a la sección protegida
        else:
            # ERROR: Si falló, guardamos un mensaje de alerta que se pintará en el HTML
            messages.error(request, 'Usuario o contraseña incorrectos.')
            
    return render(request, 'login.html')


def logout_view(request):
    """
    VISTA DE CIERRE DE SESIÓN:
    Borra las cookies del navegador y destruye la sesión activa en el servidor.
    """
    logout(request)
    return redirect('landing') # Al salir, lo devuelve a la página de inicio pública


# ==============================================================================
# PROTECCIÓN DE RUTA (EL GUARDIÁN DEL SISTEMA)
# El decorador '@login_required' intercepta la petición. Si un usuario intenta poner
# /dashboard/ en la barra de direcciones sin estar logueado, Django lo rebota al login.
# ==============================================================================
@login_required
def dashboard_view(request):
    """
    VISTA PRIVADA: Panel Científico de IA.
    Esta función solo se ejecuta si el usuario pasó la barrera de seguridad anterior.
    Aquí preparamos los datos tecnológicos que se transformarán en tarjetas holográficas.
    """
    
    # ESTRUCTURA DE DATOS: Creamos una lista de diccionarios en Python.
    # Cada diccionario representa un tipo de red neuronal con su nombre, descripción,
    # un ícono en código vectorial (SVG) y las clases de color neón para el holograma.
    tipos_redes = [
        {
            'nombre': 'Redes Neuronales Convolucionales (CNN)',
            'uso': 'Procesamiento de imágenes, visión artificial y reconocimiento de rostros de forma matemática.',
            # SVG: Dibujo vectorial de una cámara fotográfica/ojo digital
            'svg': '<svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="w-6 h-6"><path stroke-linecap="round" stroke-linejoin="round" d="M6.827 6.175A2.31 2.31 0 0 1 5.186 7.23c-.38.054-.757.112-1.134.175C2.999 7.58 2.25 8.507 2.25 9.574V18a2.25 2.25 0 0 0 2.25 2.25h15A2.25 2.25 0 0 0 21.75 18V9.574c0-1.067-.75-1.994-1.802-2.169a47.865 47.865 0 0 0-1.134-.175 2.31 2.31 0 0 1-1.64-1.055l-.822-1.316a2.192 2.192 0 0 0-1.736-1.039 48.774 48.774 0 0 0-5.232 0 2.192 2.192 0 0 0-1.736 1.039l-.821 1.316Z" /><path stroke-linecap="round" stroke-linejoin="round" d="M16.5 12.75a4.5 4.5 0 1 1-9 0 4.5 4.5 0 0 1 9 0ZM18.75 10.5h.008v.008h-.008V10.5Z" /></svg>',
            'color': 'from-cyan-500/20 to-cyan-400 shadow-cyan-500/50 text-cyan-400'
        },
        {
            'nombre': 'Redes Neuronales Recurrentes (RNN)',
            'uso': 'Procesamiento de lenguaje natural, traducción automática y análisis de secuencias temporales porque tienen memoria.',
            # SVG: Dibujo vectorial de flechas cíclicas que representan iteración o bucles
            'svg': '<svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="w-6 h-6"><path stroke-linecap="round" stroke-linejoin="round" d="M16.023 9.348h4.992v-.001M2.985 19.644v-4.992m0 0h4.992m-4.993 0 3.181 3.183a8.25 8.25 0 0 0 13.803-3.7M4.031 9.865a8.25 8.25 0 0 1 13.803-3.7l3.181 3.182m0-4.991v4.99" /></svg>',
            'color': 'from-purple-500/20 to-purple-400 shadow-purple-500/50 text-purple-400'
        },
        {
            'nombre': 'Transformers',
            'uso': 'Modelos masivos de lenguaje (como GPT). Procesan textos gigantescos en paralelo analizando el contexto completo de una frase.',
            # SVG: Dibujo vectorial de un rayo que representa velocidad y procesamiento paralelo masivo
            'svg': '<svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="w-6 h-6"><path stroke-linecap="round" stroke-linejoin="round" d="m3.75 13.5 10.5-11.25L12 10.5h8.25L9.75 21.75 12 13.5H3.75Z" /></svg>',
            'color': 'from-emerald-500/20 to-emerald-400 shadow-emerald-500/50 text-emerald-400'
        }
    ]
    
    # CONTEXTO: Metemos la lista dentro de un diccionario para "inyectarla" en el HTML
    contexto = {
        'redes': tipos_redes
    }
    
    # RENDERIZADO: Combinamos la plantilla física HTML con los datos vivos de Python
    return render(request, 'dashboard.html', contexto)