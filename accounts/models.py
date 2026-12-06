from django.db import models
from django.contrib.auth.models import AbstractUser
class costomuser(AbstractUser):
    ROLL_CHOICES=[
        ('empolyer','Employer'),('seeker','job seeker'),
    ]
    role=models.CharField(max_length=20,choices=ROLL_CHOICES, default='seeker')
    def __str__(self):
        return self.username