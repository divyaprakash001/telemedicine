from django.shortcuts import render
from rest_framework import viewsets,permissions
from .models import Appointment
from .serializers import AppointmentSerializer

import logging

logging.basicConfig(filename="telemedicine.log", level=logging.DEBUG,format= '%(asctime)s %(name)s %(levelname)s %(message)s')


# Create your views here.
class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "doctor":
            logging.info(f"Doctor {user.username} fetching their appointments.")
            return Appointment.objects.filter(doctor=user)
        logging.info(f"Patient {user.username} fetching their appointments.")
        return Appointment.objects.filter(patient=user)

    def perform_create(self, serializer):
      try:
        appointment = serializer.save(patient=self.request.user)
        logging.info(f"Appointment created: Patient={self.request.user.username}, Doctor={appointment.doctor.username}, ID={appointment.id}")
      except Exception as e:
        logging.error(f"Error creating appointment by {self.request.user.username}: {e}", exc_info=True)
        raise

    