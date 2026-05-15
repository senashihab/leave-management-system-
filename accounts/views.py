from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from student.models import StudentProfile

# LOGIN VIEW
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )
        if user is not None:
            login(request, user)
            return redirect('student_dashboard')
        else:
            messages.error(request, "Invalid Credentials")

    return render(request, 'login.html')

# REGISTER VIEW
def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        department = request.POST['department']
        year = request.POST['year']
        phone = request.POST['phone']

        # CHECK USERNAME EXISTS
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        # CREATE USER
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # CREATE PROFILE
        StudentProfile.objects.create(
            user=user,
            department=department,
            year=year,
            phone=phone
        )

        messages.success(request, "Registration Successful")
        return redirect('login')

    return render(request, 'register.html')

# LOGOUT VIEW
def logout_view(request):
    logout(request)
    return redirect('login')