from django.conf import settings
from django.db import models
from jobs.models import Job

class Application(models.Model):
    class Status(models.TextChoices):
        SUBMITTED = "Submitted", "Submitted"
        REVIEWING = "Reviewing", "Reviewing"
        SHORTLISTED = "Shortlisted", "Shortlisted"
        REJECTED = "Rejected", "Rejected"

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    applicant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="applications")
    cover_message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.SUBMITTED)
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["job", "applicant"], name="one_application_per_job_user")
        ]
        ordering = ["-applied_at"]

    def __str__(self):
        return f"{self.applicant.username} - {self.job.title}"
