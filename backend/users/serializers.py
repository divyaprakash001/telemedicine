from rest_framework import serializers
from .models import CustomUser
from django.contrib.auth.hashers import make_password

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
      model = CustomUser
      fields = ["id", "username", "email", "password", "role", "is_online"]
      read_only_fields = ["is_online"]

    def create(self, validated_data):
        validated_data["password"] = make_password(validated_data["password"])
        return super().create(validated_data)


class DoctorSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
      model = CustomUser
      fields = ["id", "username", "email", "password", "role", "is_online"]
      read_only_fields = ["role", "is_online"]

    def create(self, validated_data):
      validated_data["password"] = make_password(validated_data["password"])
      validated_data["role"] = "doctor" 
      return super().create(validated_data)


class PatientSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
      model = CustomUser
      fields = ["id", "username", "email", "password", "role"]
      read_only_fields = ["role"] 

    def create(self, validated_data):
      validated_data["password"] = make_password(validated_data["password"])
      validated_data["role"] = "patient"
      return super().create(validated_data)
