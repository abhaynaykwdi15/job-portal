from django.db import models
from django.contrib.auth.models import User
from jobs.models import Job


STATUS_CHOICES = [
    ('Pending', 'Pending'),
    ('Shortlisted', 'Shortlisted'),
    ('Rejected', 'Rejected'),
    ('Selected', 'Selected'),
]


class Application(models.Model):
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    cover_letter = models.TextField(blank=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Pending')
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.applicant} -> {self.job} ({self.status})"
