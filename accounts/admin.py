from django.contrib import admin
from .models import JobSeekerProfile, CompanyProfile


@admin.register(JobSeekerProfile)
class JobSeekerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'location', 'created_at')
    search_fields = ('user__username', 'full_name')


@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'user', 'website')
    search_fields = ('company_name',)
