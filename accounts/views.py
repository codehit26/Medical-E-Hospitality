from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from patient.models import Patient


def home(request):
    return render(request, 'home.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # 🔁 AUTO REDIRECT BASED ON ROLE
            if user.is_staff:
                return redirect('admin_dashboard')

            elif hasattr(user, 'doctor'):
                return redirect('doctor_dashboard')

            elif hasattr(user, 'patient'):
                return redirect('patient_dashboard')

            else:
                return redirect('home')
            
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


def register(request):
    if request.method == "POST":
        user = User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        Patient.objects.create(
            user=user,
            age=request.POST['age'],
            address=request.POST['address']
        )
        return redirect('login')
    return render(request, 'register.html')


def logout_view(request):
    logout(request)
    return redirect('login')