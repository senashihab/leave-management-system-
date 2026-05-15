from django.db import models
from django.contrib.auth.models import User


# Student Profile Model
class StudentProfile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    department = models.CharField(max_length=100)

    year = models.IntegerField()

    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.user.username



# Leave Application Model
class LeaveApplication(models.Model):

    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    )

    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)

    reason = models.TextField()

    from_date = models.DateField()

    to_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    applied_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.student.user.username