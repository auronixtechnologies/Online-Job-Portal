"""
URL configuration for jobportal_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from . import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app import views
    2. Add a URL to urlpatterns:  path('', views.Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.users.views_templates import (
    IndexView, JobsListView, register_view, login_view, 
    logout_view, dashboard_view, employer_dashboard_view,
    profile_view, applications_view, saved_jobs_view, settings_view,
    JobDetailView, CompaniesListView, employer_jobs_view,
    employer_applications_view, employer_profile_view, employer_settings_view
)

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # Template views - Job Seeker Routes
    path('', IndexView.as_view(), name='index'),
    path('jobs/', JobsListView.as_view(), name='jobs-list'),
    path('jobs/<int:pk>/', JobDetailView.as_view(), name='job-detail'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('profile/', profile_view, name='profile'),
    path('applications/', applications_view, name='applications'),
    path('saved-jobs/', saved_jobs_view, name='saved-jobs'),
    path('settings/', settings_view, name='settings'),
    path('companies/', CompaniesListView.as_view(), name='companies'),
    
    # Template views - Employer Routes
    path('employer/dashboard/', employer_dashboard_view, name='employer-dashboard'),
    path('employer/jobs/', employer_jobs_view, name='employer-jobs'),
    path('employer/applications/', employer_applications_view, name='employer-applications'),
    path('employer/profile/', employer_profile_view, name='employer-profile'),
    path('employer/settings/', employer_settings_view, name='employer-settings'),
    
    # API URLs
    path('api/auth/', include('apps.users.urls')),
    path('api/jobs/', include('apps.jobs.urls')),
    path('api/applications/', include('apps.applications.urls')),
    path('api/companies/', include('apps.companies.urls')),
    path('api/notifications/', include('apps.notifications.urls')),
    path('api/reviews/', include('apps.reviews.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
