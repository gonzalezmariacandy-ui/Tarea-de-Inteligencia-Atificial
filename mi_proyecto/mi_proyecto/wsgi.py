"""
CONFIGURACIÓN WSGI PARA EL PROYECTO
==============================================================================
EXPLICACIÓN PARA LA EXPOSICIÓN ORAL:
WSGI (Web Server Gateway Interface) es el estándar de Python para comunicar 
nuestro código de Django con los servidores web (como Apache, Nginx o el servidor
local de desarrollo). Es el punto de entrada que procesa las peticiones web.
==============================================================================
"""

import os
from django.core.wsgi import get_wsgi_application

# Le indicamos a Django dónde están las configuraciones globales del proyecto
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mi_proyecto.settings')

# Levantamos la aplicación lista para escuchar conexiones web
application = get_wsgi_application()