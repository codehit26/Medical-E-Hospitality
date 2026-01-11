from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.shortcuts import render, get_object_or_404, redirect
from doctor.models import Appointment
from .models import Facility,UserProfile

def is_admin(user):
    return user.is_staff

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    context = {
        'total_users': User.objects.count(),
        'appointments_count': Appointment.objects.count(),
        'facilities_count': Facility.objects.count(),
    }
    return render(request, 'admin/dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def user_management(request):
    users = UserProfile.objects.select_related('user')
    return render(request, 'admin/user_management.html', {
        'users': users
    })

@login_required
@user_passes_test(is_admin)
def update_user(request, user_id):
    profile = get_object_or_404(UserProfile, id=user_id)

    if request.method == 'POST':
        profile.role = request.POST.get('role')
        profile.is_active = request.POST.get('is_active') == 'on'
        profile.user.is_active = profile.is_active
        profile.user.save()
        profile.save()

        return redirect('user_management')

    return render(request, 'admin/update_user.html', {
        'profile': profile
    })


def facility_list(request):
    facilities = Facility.objects.all()
    return render(request, 'admin/facilities.html', {
        'facilities': facilities
    })


def facility_detail(request, facility_id):
    facility = get_object_or_404(Facility, id=facility_id)
    return render(request, 'admin/facility_detail.html', {
        'facility': facility
    })


@login_required
@user_passes_test(is_admin)
def appointment_management(request):
    appointments = Appointment.objects.all().order_by('-date', '-time')

    return render(request, 'admin/appointments.html', {
        'appointments': appointments
    })

@login_required
@user_passes_test(is_admin)
def update_appointment_status(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    if request.method == "POST":
        appointment.status = request.POST.get('status')
        appointment.save()
        return redirect('admin_appointments')

    return render(request, 'admin/update_appointment.html', {
        'appointment': appointment
    })
