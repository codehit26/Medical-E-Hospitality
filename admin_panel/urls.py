from django.urls import path
from . import views

urlpatterns = [
    path('', views.admin_dashboard, name='admin_dashboard'),
    path('users/', views.user_management, name='user_management'),
    path('users/update/<int:user_id>/', views.update_user, name='update_user'),
    path('facilities/', views.facility_list, name='facility_list'),
    path('facilities/<int:facility_id>/', views.facility_detail, name='facility_detail'),
    path('appointments/', views.appointment_management, name='admin_appointments'),
    path('appointments/<int:appointment_id>/update/', views.update_appointment_status, name='update_appointment'),
]
