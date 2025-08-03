from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from appointments.models import Appointment

User = get_user_model()

class AppointmentTests(APITestCase):

    def setUp(self):
      # Create doctor and patient
      self.doctor = User.objects.create_user(username="doctor1", password="pass123", role="doctor")
      self.patient = User.objects.create_user(username="patient1", password="pass123", role="patient")

      # Login patient and get token
      response = self.client.post("/api/token/", {"username": "patient1", "password": "pass123"})
      self.access_token = response.data["access"]

      self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.access_token}")

    def test_create_appointment(self):
      """Test patient can create an appointment"""
      data = {"doctor": self.doctor.id, "status": "Active"}
      response = self.client.post("/api/appointments/", data)

      self.assertEqual(response.status_code, status.HTTP_201_CREATED)
      self.assertEqual(response.data["status"], "Active")
      self.assertEqual(response.data["doctor"], self.doctor.id)

    def test_get_appointments(self):
      """Test patient can view their appointments"""
      # Create an appointment here manually
      Appointment.objects.create(patient=self.patient, doctor=self.doctor, status="Pending")

      response = self.client.get("/api/appointments/")

      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertTrue(len(response.data) > 0)
