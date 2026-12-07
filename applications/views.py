from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, render, redirect
from accounts.models import User
from jobs.models import Job
from .forms import ApplicationForm, StatusForm
from .models import Application

@login_required
def apply_job(request, job_id):
    if request.user.role != User.Role.SEEKER:
        return HttpResponseForbidden("Only job seekers can apply.")
    job = get_object_or_404(Job, pk=job_id, is_active=True)
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.info(request, "You have already applied for this job.")
        return redirect("job_detail", pk=job.pk)
    form = ApplicationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        application = form.save(commit=False)
        application.job = job
        application.applicant = request.user
        application.save()
        messages.success(request, "Your application was submitted.")
        return redirect("my_applications")
    return render(request, "applications/apply.html", {"form": form, "job": job})

@login_required
def my_applications(request):
    if request.user.role != User.Role.SEEKER:
        return HttpResponseForbidden("Job seeker access only.")
    applications = Application.objects.filter(applicant=request.user).select_related("job")
    return render(request, "applications/my_applications.html", {"applications": applications})

@login_required
def applicants(request, job_id):
    job = get_object_or_404(Job, pk=job_id)
    if job.recruiter_id != request.user.id:
        return HttpResponseForbidden("You can view applicants only for your own jobs.")
    applications = job.applications.select_related("applicant")
    return render(request, "applications/applicants.html", {"job": job, "applications": applications})

@login_required
def update_status(request, application_id):
    application = get_object_or_404(Application, pk=application_id)
    if application.job.recruiter_id != request.user.id:
        return HttpResponseForbidden("You cannot update this application.")
    form = StatusForm(request.POST or None, instance=application)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Application status updated.")
        return redirect("applicants", job_id=application.job_id)
    return render(request, "applications/update_status.html", {"form": form, "application": application})
