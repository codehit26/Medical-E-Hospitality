from django.db import models
from django.contrib.auth.models import User
from patient.models import Patient

class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
        ('Completed', 'Completed'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    department = models.CharField(max_length=100, blank=True)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')

    class Meta:
        unique_together = ('doctor', 'date', 'time')  # 🔒 Prevent double booking

    def __str__(self):
        return f"{self.patient.user.username} - {self.doctor.user.username}"



class Prescription(models.Model):
    appointment = models.OneToOneField(
        'Appointment',
        on_delete=models.CASCADE
    )
    doctor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='doctor_prescriptions'
    )
    patient = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='patient_prescriptions'
    )
    medicines = models.TextField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    sent_to_pharmacy = models.BooleanField(default=False)

    def __str__(self):
        return f"Prescription for {self.appointment.patient.user.username}"