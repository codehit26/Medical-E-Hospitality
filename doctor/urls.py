from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.doctor_dashboard, name='doctor_dashboard'),

    # Patient Management
    path('patients/', views.doctor_patients, name='doctor_patients'),
    path('patients/<int:patient_id>/', views.patient_records, name='patient_records'),

    # Appointment Schedule (view only)
    path('schedule/', views.doctor_schedule, name='doctor_schedule'),

    # E-Prescription
    path('prescriptions/', views.prescription_list, name='prescription_list'),
    path('prescribe/<int:appointment_id>/', views.prescribe, name='prescribe'),
]

