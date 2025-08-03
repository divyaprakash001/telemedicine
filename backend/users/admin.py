from django.contrib import admin
from .models import CustomUser

# Register your models here.
class UserAdmin(admin.ModelAdmin):
  list_display = ['id','email','role','is_online']
  list_editable = ['is_online']

admin.site.register(CustomUser,UserAdmin)