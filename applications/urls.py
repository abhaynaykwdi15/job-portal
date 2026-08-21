from django.urls import path
from . import views

app_name = 'applications'

urlpatterns = [
    path('my/', views.my_applications, name='my_applications'),
    path('recruiter/', views.recruiter_applicants, name='recruiter_applicants'),
    path('update/<int:pk>/', views.update_status, name='update_status'),
]
