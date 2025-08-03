from rest_framework import viewsets,permissions,status
from .models import CustomUser
from .serializers import UserSerializer, DoctorSerializer,PatientSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
import logging

logging.basicConfig(filename="telemedicine.log", level=logging.DEBUG,format= '%(asctime)s %(name)s %(levelname)s %(message)s')


# Create your views here.

class UserViewSet(viewsets.ModelViewSet):
  queryset=CustomUser.objects.all()
  serializer_class = UserSerializer
  permission_classes = [permissions.IsAuthenticated]

  def get_permissions(self):
    if self.action == 'create':
      logging.info("User registration attempt")
      return []
    return [permissions.IsAuthenticated()]
  
  @action(detail=False, methods=['get'], url_path='doctors/online')
  def online_doctors(self, request):
    doctors = CustomUser.objects.filter(role="doctor", is_online=True)
    logging.info(f"{request.user.username} fetched online doctors list ({doctors.count()} doctors)")
    serializer = self.get_serializer(doctors, many=True)
    return Response(serializer.data)



class DoctorViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.filter(role='doctor')
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_permissions(self):
      if self.action == 'create':
        return []  
      return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
      obj = serializer.save(role="doctor")
      logging.info(f"✅ Doctor created: {obj.username}")

    def destroy(self, request, *args, **kwargs):
      instance = self.get_object()
      if request.user != instance:
          logging.warning(f"Unauthorized delete attempt by {request.user.username} on doctor {instance.username}")
          return Response({"detail": "You can delete only your own account."}, status=status.HTTP_403_FORBIDDEN)
      logging.info(f"Doctor {instance.username} deleted their account.")
      self.perform_destroy(instance)
      return Response({"detail": "Account deleted successfully."},status=status.HTTP_204_NO_CONTENT)


class PatientViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.filter(role='patient')
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_permissions(self):
      if self.action == 'create':
          return [] 
      return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
      obj = serializer.save(role="patient") 
      logging.info(f"✅ Patient created: {obj.username}")

    def destroy(self, request, *args, **kwargs):
      instance = self.get_object()
      if request.user != instance:
          logging.warning(f"Unauthorized delete attempt by {request.user.username} on patient {instance.username}")
          return Response({"detail": "You can delete only your own account."}, status=status.HTTP_403_FORBIDDEN)
      logging.info(f"Patient {instance.username} deleted their account.")
      self.perform_destroy(instance)
      return Response({"detail": "Account deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
