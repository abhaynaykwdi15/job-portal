from django.shortcuts import render, get_object_or_404, redirect
from .models import Job
from accounts.models import CompanyProfile
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from applications.models import Application
from django.contrib import messages
from .forms import JobForm


def home(request):
    featured_jobs = Job.objects.filter(is_active=True).order_by('-created_at')[:6]
    return render(request, 'home.html', {'jobs': featured_jobs})


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def companies(request):
    company_list = CompanyProfile.objects.order_by('company_name')
    featured_company_jobs = Job.objects.filter(
        company__company_name__iexact='LIST Software Pvt. Ltd',
        is_active=True,
    ).order_by('-created_at')
    return render(request, 'companies.html', {
        'companies': company_list,
        'featured_company_jobs': featured_company_jobs,
    })


def job_list(request):
    qs = Job.objects.filter(is_active=True).order_by('-created_at')
    query = request.GET.get('q')
    location = request.GET.get('location')
    job_type = request.GET.get('job_type')
    company = request.GET.get('company')
    if query:
        qs = qs.filter(title__icontains=query)
    if location:
        qs = qs.filter(location__icontains=location)
    if job_type:
        qs = qs.filter(job_type=job_type)
    if company:
        qs = qs.filter(company__company_name__icontains=company)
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
def create_job(request):
    company = getattr(request.user, 'company_profile', None)
    if company is None:
        messages.error(request, 'Use a recruiter account with a company profile to post job openings.')
        return redirect('companies')

    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.company = company
            job.save()
            messages.success(request, 'Your job opening has been published.')
            return redirect('jobs:job_detail', pk=job.pk)
    else:
        form = JobForm()
    return render(request, 'jobs/job_form.html', {'form': form})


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
