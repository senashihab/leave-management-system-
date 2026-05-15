from django.urls import path
from .views import (
    student_dashboard,
    apply_leave,
    leave_history,
    student_profile,
)

urlpatterns = [
    path('dashboard/', student_dashboard, name='student_dashboard'),
    path('apply-leave/', apply_leave, name='apply_leave'),
    path('leave-history/', leave_history, name='leave_history'),
    path('profile/', student_profile, name = 'student_profile'),
]