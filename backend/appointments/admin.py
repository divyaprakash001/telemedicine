from django.contrib import admin

from .models import Appointment
# Register your models here.
class AppointmentAdmin(admin.ModelAdmin):
  list_display = ['patient','doctor','status','timestamp']
  list_display_links = ['patient','doctor']

admin.site.register(Appointment,AppointmentAdmin)