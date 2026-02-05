from rest_framework import serializers
from .models import JobListing, SavedJob
from apps.users.serializers import UserSerializer


class JobListingSerializer(serializers.ModelSerializer):
    employer = UserSerializer(read_only=True)
    
    class Meta:
        model = JobListing
        fields = ['id', 'employer', 'title', 'description', 'requirements', 'skills_required', 
                  'job_type', 'location', 'salary_min', 'salary_max', 'experience_required', 
                  'status', 'posted_at', 'updated_at', 'deadline', 'views']
        read_only_fields = ['id', 'posted_at', 'updated_at', 'views']


class SavedJobSerializer(serializers.ModelSerializer):
    job = JobListingSerializer(read_only=True)
    
    class Meta:
        model = SavedJob
        fields = ['id', 'job', 'saved_at']
        read_only_fields = ['id', 'saved_at']
