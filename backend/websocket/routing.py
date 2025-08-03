from django.urls import re_path
from .consumers import DoctorStatusConsumer

websocket_urlpatterns = [
    re_path(r'ws/doctor-status/(?P<doctor_id>\w+)/$', DoctorStatusConsumer.as_asgi()),
]
