from django.db import models
from users.models import CustomUser

# Create your models here.
class Appointment(models.Model):
  STATUS_CHOICE = (
    ("Active","Active"),
    ("Pending","Pending"),
  )
  patient = models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name="patient_appointments")
  doctor = models.ForeignKey(CustomUser, on_delete=models.CASCADE,related_name="doctor_appointments")
  status = models.CharField(max_length=20, choices=STATUS_CHOICE ,default="Pending")
  timestamp = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return f"{self.patient} - {self.doctor} - {self.pk}"
  