from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Application


@login_required
def my_applications(request):
    apps = Application.objects.filter(applicant=request.user).order_by('-applied_at')
    return render(request, 'seeker/applications.html', {'applications': apps})


@login_required
def recruiter_applicants(request):
    # Shows applications for recruiter-owned jobs
    apps = Application.objects.filter(job__company__user=request.user).order_by('-applied_at')
    return render(request, 'recruiter/applicants.html', {'applications': apps})


@login_required
def update_status(request, pk):
    if request.method == 'POST':
        status = request.POST.get('status')
        app = Application.objects.get(pk=pk)
        # permission check: recruiter owns the job
        if app.job.company.user != request.user:
            return redirect('applications:recruiter_applicants')
        app.status = status
        app.save()
    return redirect('applications:recruiter_applicants')
