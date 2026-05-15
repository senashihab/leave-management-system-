from django.shortcuts import render, redirect

from django.contrib.auth import authenticate, login

from django.contrib import messages

from student.models import LeaveApplication



# ADMIN LOGIN
def admin_login(request):

    if request.method == 'POST':

        username = request.POST['username']

        password = request.POST['password']


        user = authenticate(
            request,
            username=username,
            password=password
        )


        # CHECK SUPERUSER
        if user is not None and user.is_superuser:

            login(request, user)

            return redirect('admin_dashboard')

        else:

            messages.error(
                request,
                "Invalid Admin Credentials"
            )


    return render(request, 'admin_login.html')



# ADMIN DASHBOARD
def admin_dashboard(request):

    leaves = LeaveApplication.objects.all()

    context = {

        'leaves': leaves
    }

    return render(
        request,
        'admin_dashboard.html',
        context
    )



# APPROVE LEAVE
def approve_leave(request, leave_id):

    leave = LeaveApplication.objects.get(id=leave_id)

    leave.status = 'Approved'

    leave.save()

    return redirect('admin_dashboard')



# REJECT LEAVE
def reject_leave(request, leave_id):

    leave = LeaveApplication.objects.get(id=leave_id)

    leave.status = 'Rejected'

    leave.save()

    return redirect('admin_dashboard')