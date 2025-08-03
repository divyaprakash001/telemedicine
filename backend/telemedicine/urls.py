from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from users.views import UserViewSet, DoctorViewSet,PatientViewSet
from appointments.views import AppointmentViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView


router = DefaultRouter()
router.register(r'users',UserViewSet)
router.register(r'doctors',DoctorViewSet,basename='doctors')
router.register(r'patients',PatientViewSet,basename='patients')
router.register(r'appointments',AppointmentViewSet,basename='appointments')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path("api/schema/", SpectacularAPIView.as_view(), name="schema"), 
    path("api/schema/swagger-ui/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"), 
]


