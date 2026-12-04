from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from jobs import views as jobs_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', jobs_views.home, name='home'),
    path('about/', jobs_views.about, name='about'),
    path('contact/', jobs_views.contact, name='contact'),
    path('companies/', jobs_views.companies, name='companies'),
    path('accounts/', include('accounts.urls')),
    path('jobs/', include('jobs.urls')),
    path('applications/', include('applications.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
