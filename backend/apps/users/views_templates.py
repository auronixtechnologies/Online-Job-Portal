from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.generic import TemplateView
from apps.jobs.models import JobListing
from apps.users.models import UserProfile
from apps.applications.models import JobApplication


class IndexView(TemplateView):
    template_name = 'index.html'


class JobsListView(TemplateView):
    template_name = 'jobs_list.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['jobs'] = JobListing.objects.filter(status='open')[:20]
        return context


@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.method == 'POST':
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        role = request.POST.get('role', 'seeker')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        
        if password != confirm_password:
            return render(request, 'register.html', {'error': 'Passwords do not match'})
        
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})
        
        if User.objects.filter(email=email).exists():
            return render(request, 'register.html', {'error': 'Email already registered'})
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role,
            first_name=first_name,
            last_name=last_name
        )
        
        if role == 'seeker':
            UserProfile.objects.create(user=user)
        
        login(request, user)
        return redirect('dashboard' if role == 'seeker' else 'employer-dashboard')
    
    return render(request, 'register.html')


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.method == 'POST':
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard' if user.role == 'seeker' else 'employer-dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    
    return render(request, 'login.html')


@login_required(login_url='login')
def logout_view(request):
    logout(request)
    return redirect('index')


@login_required(login_url='login')
def dashboard_view(request):
    if request.user.role != 'seeker':
        return redirect('index')
    
    context = {
        'applications': JobApplication.objects.filter(user=request.user)[:5],
        'user_profile': UserProfile.objects.get(user=request.user) if hasattr(request.user, 'seeker_profile') else None,
    }
    return render(request, 'dashboard.html', context)


@login_required(login_url='login')
def employer_dashboard_view(request):
    if request.user.role != 'employer':
        return redirect('index')
    
    context = {
        'jobs': JobListing.objects.filter(employer=request.user)[:10],
        'applications': JobApplication.objects.filter(job__employer=request.user)[:10],
    }
    return render(request, 'employer_dashboard.html', context)


@login_required(login_url='login')
def profile_view(request):
    if request.user.role != 'seeker':
        return redirect('index')
    
    user_profile = UserProfile.objects.get(user=request.user) if hasattr(request.user, 'seeker_profile') else None
    context = {
        'user_profile': user_profile,
    }
    return render(request, 'profile.html', context)


@login_required(login_url='login')
def applications_view(request):
    if request.user.role != 'seeker':
        return redirect('index')
    
    context = {
        'applications': JobApplication.objects.filter(user=request.user),
    }
    return render(request, 'applications.html', context)


@login_required(login_url='login')
def saved_jobs_view(request):
    if request.user.role != 'seeker':
        return redirect('index')
    
    context = {}
    return render(request, 'saved_jobs.html', context)


@login_required(login_url='login')
def settings_view(request):
    context = {}
    return render(request, 'settings.html', context)


class JobDetailView(TemplateView):
    template_name = 'job_detail.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        job_id = self.kwargs.get('pk')
        try:
            context['job'] = JobListing.objects.get(id=job_id)
        except JobListing.DoesNotExist:
            context['job'] = None
        return context


class CompaniesListView(TemplateView):
    template_name = 'companies.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from apps.companies.models import CompanyProfile
        context['companies'] = CompanyProfile.objects.all()[:20]
        return context


@login_required(login_url='login')
def employer_jobs_view(request):
    if request.user.role != 'employer':
        return redirect('index')
    
    context = {
        'jobs': JobListing.objects.filter(employer=request.user),
    }
    return render(request, 'employer_jobs.html', context)


@login_required(login_url='login')
def employer_applications_view(request):
    if request.user.role != 'employer':
        return redirect('index')
    
    context = {
        'applications': JobApplication.objects.filter(job__employer=request.user),
    }
    return render(request, 'employer_applications.html', context)


@login_required(login_url='login')
def employer_profile_view(request):
    if request.user.role != 'employer':
        return redirect('index')
    
    context = {}
    return render(request, 'employer_profile.html', context)


@login_required(login_url='login')
def employer_settings_view(request):
    if request.user.role != 'employer':
        return redirect('index')
    
    context = {}
    return render(request, 'employer_settings.html', context)
