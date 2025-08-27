
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DoctorViewSet, AppointmentViewSet, health

router = DefaultRouter()
router.register('doctors', DoctorViewSet, basename='doctors')
router.register('appointments', AppointmentViewSet, basename='appointments')

urlpatterns = [
    path('', include(router.urls)),
    path('health/', health),
]
