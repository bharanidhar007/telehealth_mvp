
from django.db import models
from django.contrib.auth.models import User

class DoctorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialty = models.CharField(max_length=120)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.specialty}"

class Appointment(models.Model):
    patient = models.ForeignKey(User, related_name='patient_appointments', on_delete=models.CASCADE)
    doctor = models.ForeignKey(DoctorProfile, related_name='appointments', on_delete=models.CASCADE)
    datetime = models.DateTimeField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=30, default='scheduled')

    def __str__(self):
        return f"Appt {self.id} with {self.doctor} at {self.datetime}"
