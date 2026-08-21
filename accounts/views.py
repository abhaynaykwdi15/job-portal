from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import UserRegisterForm, JobSeekerProfileForm, CompanyProfileForm
from .models import JobSeekerProfile, CompanyProfile


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data['email']
            user.save()
            user_type = form.cleaned_data['user_type']
            if user_type == 'seeker':
                JobSeekerProfile.objects.create(user=user, full_name=form.cleaned_data.get('full_name') or '')
            else:
                CompanyProfile.objects.create(user=user, company_name=form.cleaned_data.get('full_name') or user.username)
            messages.success(request, 'Registration successful. You can now log in.')
            return redirect('accounts:login')
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('/')


@login_required
def seeker_profile(request):
    profile, _ = JobSeekerProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = JobSeekerProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated')
            return redirect('accounts:seeker_profile')
    else:
        form = JobSeekerProfileForm(instance=profile)
    return render(request, 'seeker/profile.html', {'form': form})


@login_required
def recruiter_company_profile(request):
    profile, _ = CompanyProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = CompanyProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Company profile updated')
            return redirect('accounts:company_profile')
    else:
        form = CompanyProfileForm(instance=profile)
    return render(request, 'recruiter/company_profile.html', {'form': form})
