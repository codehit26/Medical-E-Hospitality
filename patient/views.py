from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .models import Patient
from doctor.models import Appointment, Prescription, Doctor
from billing.models import Bill
from resources.models import HealthResource
from django.contrib import messages


# PATIENT REGISTRATION
# -------------------------------
def patient_register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        phone = request.POST['phone']
        address = request.POST['address']

        user = User.objects.create_user(
            username=username,
            password=password
        )

        Patient.objects.create(
            user=user,
            phone=phone,
            address=address
        )


        login(request, user)

        messages.success(
            request,
            "🎉 Registration successful! Welcome to E-Hospitality."
        )

        return redirect('patient_dashboard')

        

    return render(request, 'patient/register.html')


@login_required
def patient_profile(request):
    patient = request.user.patient

    if request.method == "POST":
        patient.phone = request.POST.get('phone')
        patient.address = request.POST.get('address')
        patient.dob = request.POST.get('dob')
        patient.gender = request.POST.get('gender')
        patient.blood_group = request.POST.get('blood_group')
        patient.save()

        return redirect('patient_dashboard')

    return render(request, 'patient/profile.html', {
        'patient': patient
    })



# -------------------------------
# PATIENT DASHBOARD
# -------------------------------
@login_required
def patient_dashboard(request):
    return render(request, 'patient/dashboard.html')


# -------------------------------
# BOOK APPOINTMENT
# -------------------------------
@login_required
def book_appointment(request):
    doctors = Doctor.objects.all()
    error = None

    if request.method == "POST":
        doctor_id = request.POST['doctor']
        date = request.POST['date']
        time = request.POST['time']

        # 🔍 Check doctor availability
        if Appointment.objects.filter(
            doctor_id=doctor_id,
            date=date,
            time=time,
            status__in=['Pending', 'Confirmed']
        ).exists():
            error = "Doctor is not available at this time."

        else:
            Appointment.objects.create(
                patient=request.user.patient,
                doctor_id=doctor_id,
                date=date,
                time=time
            )
            return redirect('patient_appointments')

    return render(request, 'patient/book_appointment.html', {
        'doctors': doctors,
        'error': error
    })

@login_required
def patient_appointments(request):
    appointments = Appointment.objects.filter(
        patient=request.user.patient
    ).order_by('date', 'time')

    return render(request, 'patient/appointments.html', {
        'appointments': appointments
    })

@login_required
def reschedule_appointment(request, appointment_id):
    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        patient=request.user.patient,
        status__in=['Pending', 'Confirmed']
    )

    error = None

    if request.method == "POST":
        date = request.POST['date']
        time = request.POST['time']

        # 🔍 Check availability again
        if Appointment.objects.filter(
            doctor=appointment.doctor,
            date=date,
            time=time
        ).exclude(id=appointment.id).exists():
            error = "Doctor is not available at this time."
        else:
            appointment.date = date
            appointment.time = time
            appointment.save()
            return redirect('patient_appointments')

    return render(request, 'patient/reschedule.html', {
        'appointment': appointment,
        'error': error
    })

@login_required
def cancel_appointment(request, appointment_id):
    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        patient=request.user.patient
    )

    appointment.status = 'Cancelled'
    appointment.save()
    return redirect('patient_appointments')


@login_required
def medical_history(request):
    appointments = Appointment.objects.filter(
        patient=request.user.patient
    )

    prescriptions = Prescription.objects.filter(
        patient=request.user
    )

    return render(request, 'patient/medical_history.html', {
        'appointments': appointments,
        'prescriptions': prescriptions
    })

@login_required
def billing(request):
    bills = Bill.objects.filter(
        patient=request.user
    )
    return render(request, 'patient/billing.html', {
        'bills': bills
    })

@login_required
def health_resources(request):
    resources = HealthResource.objects.all().order_by('-created_at')
    return render(request, 'patient/health_resources.html', {
        'resources': resources
    })