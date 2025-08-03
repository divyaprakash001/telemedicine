from rest_framework import serializers
from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
  timestamp = serializers.DateTimeField(format="%d/%m/%Y %H:%M:%S", read_only=True) 
  class Meta:
    model = Appointment
    fields = '__all__'
    read_only_fields = ["patient"]