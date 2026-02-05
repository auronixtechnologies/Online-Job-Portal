from django.contrib import admin
from .models import JobListing, SavedJob


@admin.register(JobListing)
class JobListingAdmin(admin.ModelAdmin):
    list_display = ['title', 'employer', 'job_type', 'status', 'posted_at']
    list_filter = ['job_type', 'status', 'posted_at']
    search_fields = ['title', 'description', 'employer__username']
    ordering = ['-posted_at']


@admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):
    list_display = ['user', 'job', 'saved_at']
    list_filter = ['saved_at']
    search_fields = ['user__username', 'job__title']
