
from rest_framework import viewsets, status
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import DoctorProfile, Appointment
from .serializers import DoctorProfileSerializer, AppointmentSerializer, UserSerializer
from django.shortcuts import get_object_or_404
from rest_framework.decorators import action, api_view

class DoctorViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DoctorProfile.objects.select_related('user').all()
    serializer_class = DoctorProfileSerializer

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.select_related('patient','doctor__user').all()
    serializer_class = AppointmentSerializer

    def create(self, request, *args, **kwargs):
        # simple creation: patient is the first user (for demo). In real app use auth.
        patient = User.objects.first()
        doctor_data = request.data.get('doctor')
        doctor = get_object_or_404(DoctorProfile, id=doctor_data.get('id'))
        appt = Appointment.objects.create(patient=patient, doctor=doctor, datetime=request.data.get('datetime'), notes=request.data.get('notes',''))
        return Response(AppointmentSerializer(appt).data, status=status.HTTP_201_CREATED)

@api_view(['GET'])
def health(request):
    return Response({'status':'ok'})
