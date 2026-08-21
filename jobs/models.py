from django.db import models
from accounts.models import CompanyProfile
from django.utils import timezone


JOB_TYPE_CHOICES = [
    ('Full Time', 'Full Time'),
    ('Part Time', 'Part Time'),
    ('Internship', 'Internship'),
    ('Freelance', 'Freelance'),
    ('Remote', 'Remote'),
]


class Job(models.Model):
    company = models.ForeignKey(CompanyProfile, on_delete=models.CASCADE, related_name='jobs')
    title = models.CharField(max_length=255)
    description = models.TextField()
    requirements = models.TextField(blank=True)
    responsibilities = models.TextField(blank=True)
    location = models.CharField(max_length=255, blank=True)
    job_type = models.CharField(max_length=50, choices=JOB_TYPE_CHOICES, default='Full Time')
    category = models.CharField(max_length=100, blank=True)
    salary = models.CharField(max_length=100, blank=True)
    experience = models.CharField(max_length=100, blank=True)
    skills = models.CharField(max_length=255, blank=True)
    deadline = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} at {self.company}"
