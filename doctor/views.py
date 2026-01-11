from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from patient.models import Patient
from .models import Appointment, Prescription


# =========================
# Doctor Dashboard
# =========================
@login_required
def doctor_dashboard(request):
    return render(request, 'doctor/dashboard.html')


# =========================
# Patient Management
# =========================
@login_required
def doctor_patients(request):
    patients = Patient.objects.all()
    return render(request, 'doctor/patients.html', {
        'patients': patients
    })


@login_required
def patient_records(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)

    appointments = Appointment.objects.filter(patient=patient)
    prescriptions = Prescription.objects.filter(
        appointment__patient=patient
    )

    return render(request, 'doctor/patient_records.html', {
        'patient': patient,
        'appointments': appointments,
        'prescriptions': prescriptions
    })


# =========================
# Appointment Schedule (READ ONLY)
# =========================
@login_required
def doctor_schedule(request):
    appointments = Appointment.objects.filter(
        doctor=request.user.doctor
    ).select_related('patient__user')

    return render(request, 'doctor/schedule.html', {
        'appointments': appointments
    })


# =========================
# E-Prescription List
# =========================
@login_required
def prescription_list(request):
    appointments = Appointment.objects.filter(
        doctor=request.user.doctor
    ).select_related('patient__user')

    return render(request, 'doctor/prescription_list.html', {
        'appointments': appointments
    })


# =========================
# Prescribe Medicines
# =========================
@login_required
def prescribe(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    # 🔒 Prevent double prescription
    if hasattr(appointment, 'prescription'):
        return redirect('prescription_list')

    warning = None

    if request.method == "POST":
        medicines = request.POST.get("medicines")
        notes = request.POST.get("notes")

        # 💊 SIMPLE DRUG INTERACTION CHECK
        INTERACTION_DRUGS = ['warfarin', 'aspirin']
        for drug in INTERACTION_DRUGS:
            if drug.lower() in medicines.lower():
                warning = "⚠ Possible drug interaction detected"
                break

        # ⚠ If warning exists, show it instead of saving
        if warning:
            return render(request, 'doctor/prescribe.html', {
                'appointment': appointment,
                'warning': warning,
                'medicines': medicines,
                'notes': notes
            })
        
        # ✅ Save prescription (NO interaction)
        Prescription.objects.create(
            appointment=appointment,
            doctor=request.user,                        # ✅ User
            patient=appointment.patient.user,          # ✅ User
            medicines=medicines,
            notes=notes,
            sent_to_pharmacy=True
        )

        return redirect('prescription_list')
    
    return render(request, 'doctor/prescribe.html', {
        'appointment': appointment
    })