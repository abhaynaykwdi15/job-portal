from django.shortcuts import render, get_object_or_404, redirect
from .models import Job
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from applications.models import Application


def home(request):
    featured_jobs = Job.objects.filter(is_active=True).order_by('-created_at')[:6]
    return render(request, 'home.html', {'jobs': featured_jobs})


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def job_list(request):
    qs = Job.objects.filter(is_active=True).order_by('-created_at')
    query = request.GET.get('q')
    location = request.GET.get('location')
    job_type = request.GET.get('job_type')
    if query:
        qs = qs.filter(title__icontains=query)
    if location:
        qs = qs.filter(location__icontains=location)
    if job_type:
        qs = qs.filter(job_type=job_type)
    paginator = Paginator(qs, 10)
    page = request.GET.get('page')
    jobs = paginator.get_page(page)
    return render(request, 'jobs/jobs.html', {'jobs': jobs})


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    applied = False
    if request.user.is_authenticated:
        applied = Application.objects.filter(job=job, applicant=request.user).exists()
    return render(request, 'jobs/job_detail.html', {'job': job, 'applied': applied})


@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if Application.objects.filter(job=job, applicant=request.user).exists():
        return redirect('jobs:job_detail', pk=pk)
    if request.method == 'POST':
        resume = request.FILES.get('resume')
        cover_letter = request.POST.get('cover_letter', '')
        Application.objects.create(job=job, applicant=request.user, resume=resume, cover_letter=cover_letter)
        return redirect('applications:my_applications')
    return redirect('jobs:job_detail', pk=pk)
