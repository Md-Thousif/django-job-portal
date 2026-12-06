from django.db import models
from django.conf import settings

class job(models.Model):
    title=models.CharField(max_length=100)
    company=models.CharField(max_length=100)
    description=models.TextField()
    skills_required = models.TextField()
    location=models.CharField(max_length=100)
    salary=models.DecimalField(max_digits=10,decimal_places=2)
    posted_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    date_posted=models.DateField(auto_now_add=True)

    class Meta:
        ordering=['-date_posted']
    def __str__(self):
        return self.title

class application(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('shortlisted', 'Shortlisted'),
        ('rejected', 'Rejected'),
    ]
    job=models.ForeignKey(job,on_delete=models.CASCADE)
    applicant=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')
    resume=models.FileField(upload_to='resume/', null=True,blank=True)
    date_applied=models.DateField(auto_now_add=True)

    class Meta:
        unique_together=['job','applicant']

    def __str__(self):
        return f"{self.applicant} applied to {self.job}"

class empform(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE, null=True,
        blank=True
    )

    name = models.CharField(max_length=100)
    number = models.CharField(max_length=15)
    location = models.CharField(max_length=100)
    Aboutme = models.TextField()

    def __str__(self):
        return self.name

class seekerform(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE, null=True,
        blank=True
    )
    name = models.CharField(max_length=100)
    number = models.CharField(max_length=15)
    skill = models.TextField()
    education = models.CharField(max_length=200)
    resume=models.FileField(upload_to='resume/', null=True,blank=True)

    location = models.CharField(max_length=100)
    aboutme = models.TextField()

class notification(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    job = models.ForeignKey(
        job,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    message = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)

    is_read = models.BooleanField(default=False)

    def __str__(self):
        return self.message


class savedjob(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        job,
        on_delete=models.CASCADE
    )

    class Meta:
        unique_together = ('user', 'job')

    def __str__(self):
        return f"{self.user.username} saved {self.job.title}"