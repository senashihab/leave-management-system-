from django.shortcuts import render, redirect
from .models import StudentProfile, LeaveApplication
from django.contrib.auth.decorators import login_required

# STUDENT DASHBOARD
def student_dashboard(request):
    student = StudentProfile.objects.get(user=request.user)
    total_leaves = LeaveApplication.objects.filter(
        student=student
    ).count()

    approved_leaves = LeaveApplication.objects.filter(
        student=student,
        status='Approved'
    ).count()

    rejected_leaves = LeaveApplication.objects.filter(
        student=student,
        status='Rejected'
    ).count()

    pending_leaves = LeaveApplication.objects.filter(
        student=student,
        status='Pending'
    ).count()

    context = {
        'total_leaves': total_leaves,
        'approved_leaves': approved_leaves,
        'rejected_leaves': rejected_leaves,
        'pending_leaves': pending_leaves,
    }

    return render(
        request,
        'student_dashboard.html',
        context
    )

# APPLY LEAVE
@login_required
def apply_leave(request):
    if request.method == 'POST':
        reason = request.POST['reason']
        from_date = request.POST['from_date']
        to_date = request.POST['to_date']

        # GET LOGGED IN STUDENT
        student = StudentProfile.objects.get(user=request.user)

        # CREATE LEAVE APPLICATION
        LeaveApplication.objects.create(
            student=student,
            reason=reason,
            from_date=from_date,
            to_date=to_date
        )
        return redirect('leave_history')

    return render(request, 'apply_leave.html')

# LEAVE HISTORY
@login_required
def leave_history(request):

    student = StudentProfile.objects.get(user=request.user)

    leaves = LeaveApplication.objects.filter(student=student)


    total_leaves = leaves.count()

    approved_leaves = leaves.filter(
        status='Approved'
    ).count()

    rejected_leaves = leaves.filter(
        status='Rejected'
    ).count()

    pending_leaves = leaves.filter(
        status='Pending'
    ).count()


    context = {

        'leaves': leaves,

        'total_leaves': total_leaves,

        'approved_leaves': approved_leaves,

        'rejected_leaves': rejected_leaves,

        'pending_leaves': pending_leaves,
    }

    return render(
        request,
        'leave_history.html',
        context
    )

def student_profile(request):
    student = StudentProfile.objects.get(user=request.user)
    profile = {
        'username': student.user.username,
        'email': student.user.email,
        'department': student.department,
        'year': student.year,
        'phone': student.phone
    }
    return render(request, 'student_profile.html', {'profile': profile})