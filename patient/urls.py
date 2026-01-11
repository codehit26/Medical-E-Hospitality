from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.patient_register, name='patient_register'),
    path('dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('profile/', views.patient_profile, name='patient_profile'),
    path('book/', views.book_appointment, name='book_appointment'),

    path('appointments/', views.patient_appointments, name='patient_appointments'),

    path(
        'appointments/reschedule/<int:appointment_id>/',
        views.reschedule_appointment,
        name='reschedule_appointment'
    ),

    path(
        'appointments/cancel/<int:appointment_id>/',
        views.cancel_appointment,
        name='cancel_appointment'
    ),

    path('medical-history/', views.medical_history, name='medical_history'),

    path('billing/', views.billing, name='billing'),

    path('resources/', views.health_resources, name='health_resources'),
]
