from django.contrib.auth.models import AbstractUser
from django.db import models

class Student(AbstractUser):

    department = models.CharField(max_length=100)

    year = models.IntegerField()