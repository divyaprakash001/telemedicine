"""
ASGI config for telemedicine project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os
from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'telemedicine.settings')
from django.core.asgi import get_asgi_application
from channels.auth import AuthMiddlewareStack
from websocket.routing import websocket_urlpatterns
print("asgi called")

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(URLRouter(websocket_urlpatterns)),
})
# application = get_asgi_application()
