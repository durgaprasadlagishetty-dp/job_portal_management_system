from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, render, redirect
from accounts.models import User
from .forms import JobForm
from .models import Job

def home(request):
    query = request.GET.get("q", "").strip()
    jobs = Job.objects.filter(is_active=True)
    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) | Q(company__icontains=query) |
            Q(location__icontains=query) | Q(description__icontains=query)
        )
    page_obj = Paginator(jobs, 8).get_page(request.GET.get("page"))
    return render(request, "jobs/home.html", {"page_obj": page_obj, "query": query})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, "jobs/detail.html", {"job": job})

@login_required
def job_create(request):
    if request.user.role != User.Role.RECRUITER:
        return HttpResponseForbidden("Only recruiters can post jobs.")
    form = JobForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        job = form.save(commit=False)
        job.recruiter = request.user
        job.save()
        messages.success(request, "Job posted successfully.")
        return redirect("job_detail", pk=job.pk)
    return render(request, "jobs/job_form.html", {"form": form, "heading": "Post a job"})

@login_required
def job_edit(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if job.recruiter_id != request.user.id:
        return HttpResponseForbidden("You can edit only your own jobs.")
    form = JobForm(request.POST or None, instance=job)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Job updated.")
        return redirect("job_detail", pk=job.pk)
    return render(request, "jobs/job_form.html", {"form": form, "heading": "Edit job"})

@login_required
def job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if job.recruiter_id != request.user.id:
        return HttpResponseForbidden("You can delete only your own jobs.")
    if request.method == "POST":
        job.delete()
        messages.success(request, "Job deleted.")
        return redirect("home")
    return render(request, "jobs/job_confirm_delete.html", {"job": job})

@login_required
def my_jobs(request):
    if request.user.role != User.Role.RECRUITER:
        return HttpResponseForbidden("Recruiter access only.")
    return render(request, "jobs/my_jobs.html", {"jobs": Job.objects.filter(recruiter=request.user)})
