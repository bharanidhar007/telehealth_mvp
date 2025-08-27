
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import DoctorProfile, Appointment

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','username','first_name','last_name','email']

class DoctorProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    class Meta:
        model = DoctorProfile
        fields = ['id','user','specialty','bio']

class AppointmentSerializer(serializers.ModelSerializer):
    patient = UserSerializer(read_only=True)
    doctor = DoctorProfileSerializer()
    class Meta:
        model = Appointment
        fields = ['id','patient','doctor','datetime','notes','status']
