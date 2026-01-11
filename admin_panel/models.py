from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('Admin', 'Admin'),
        ('Doctor', 'Doctor'),
        ('Patient', 'Patient'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} - {self.role}"
    

class Facility(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200,blank=True)
    description = models.TextField()

    def __str__(self):
        return self.name


class Department(models.Model):
    facility = models.ForeignKey(
        Facility,
        on_delete=models.CASCADE,
        related_name='departments'
    )
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return f"{self.name} ({self.facility.name})"


class Resource(models.Model):
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='resources'
    )
    name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    status = models.CharField(
        max_length=50,
        choices=[
            ('Available', 'Available'),
            ('In Use', 'In Use'),
            ('Maintenance', 'Maintenance')
        ],
        default='Available'
    )

    def __str__(self):
        return f"{self.name} - {self.department.name}"
