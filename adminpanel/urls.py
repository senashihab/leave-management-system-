from django.urls import path

from .views import (
    admin_login,
    admin_dashboard,
    approve_leave,
    reject_leave
)

urlpatterns = [

    path(
        'login/',
        admin_login,
        name='admin_login'
    ),

    path(
        'dashboard/',
        admin_dashboard,
        name='admin_dashboard'
    ),

    path(
        'approve/<int:leave_id>/',
        approve_leave,
        name='approve_leave'
    ),

    path(
        'reject/<int:leave_id>/',
        reject_leave,
        name='reject_leave'
    ),
]