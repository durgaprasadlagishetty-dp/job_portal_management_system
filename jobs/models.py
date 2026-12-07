from django.conf import settings
from django.db import models
from django.utils import timezone

class Job(models.Model):
    title = models.CharField(max_length=150)
    company = models.CharField(max_length=150)
    location = models.CharField(max_length=120)
    job_type = models.CharField(max_length=30, choices=[
        ("Full-time", "Full-time"), ("Part-time", "Part-time"),
        ("Internship", "Internship"), ("Contract", "Contract"),
    ], default="Full-time")
    salary = models.CharField(max_length=80, blank=True)
    description = models.TextField()
    requirements = models.TextField(blank=True)
    recruiter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posted_jobs")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.company}"
