from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator


class User(AbstractUser):
    """Extended User model for job seeker and employer roles"""
    
    ROLE_CHOICES = (
        ('seeker', 'Job Seeker'),
        ('employer', 'Employer'),
    )
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='seeker')
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)
    bio = models.TextField(max_length=500, blank=True)
    phone = models.CharField(max_length=15, blank=True)
    location = models.CharField(max_length=100, blank=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='jobportal_user_set',
        blank=True,
        help_text='The groups this user belongs to.'
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='jobportal_user_set',
        blank=True,
        help_text='Specific permissions for this user.'
    )
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['role']),
        ]
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"
    
    def get_role_display(self):
        return dict(self.ROLE_CHOICES).get(self.role, self.role)


class UserProfile(models.Model):
    """Extended profile for job seekers"""
    
    EXPERIENCE_LEVEL = (
        ('fresher', 'Fresher'),
        ('0-2', '0-2 Years'),
        ('2-5', '2-5 Years'),
        ('5-10', '5-10 Years'),
        ('10+', '10+ Years'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='seeker_profile')
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_LEVEL, default='fresher')
    resume = models.FileField(upload_to='resumes/', null=True, blank=True)
    skills = models.JSONField(default=list)  # List of skills
    experience_summary = models.TextField(blank=True)
    preferred_locations = models.JSONField(default=list)
    preferred_job_types = models.JSONField(default=list)
    expected_salary = models.IntegerField(null=True, blank=True, validators=[MinValueValidator(0)])
    is_active_applicant = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Job Seeker Profile'
        verbose_name_plural = 'Job Seeker Profiles'
    
    def __str__(self):
        return f"Profile of {self.user.get_full_name()}"
