from django.db import models
from django.contrib.auth.models import AbstractUser



# Create your models here.

class CustomUser(AbstractUser):
  ROLE_CHOICES = (
    ("doctor", "Doctor"),
    ("patient", "Patient")
  )
  role = models.CharField( max_length=15, choices=ROLE_CHOICES)
  is_online = models.BooleanField(default=False)
  