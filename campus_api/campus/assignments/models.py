from django.db import models
from students.models import Student


class Assignment(models.Model):

    STATUS_CHOICES = [

        ('Pending', 'Pending'),

        ('Submitted', 'Submitted'),

        ('Approved', 'Approved')

    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    description = models.TextField()

    subject = models.CharField(max_length=100)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)
