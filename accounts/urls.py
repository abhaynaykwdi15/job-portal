from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('seeker/profile/', views.seeker_profile, name='seeker_profile'),
    path('recruiter/company/', views.recruiter_company_profile, name='company_profile'),
]
