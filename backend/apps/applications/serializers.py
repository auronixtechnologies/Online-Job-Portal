from rest_framework import serializers
from .models import JobApplication
from apps.jobs.serializers import JobListingSerializer
from apps.users.serializers import UserSerializer


class JobApplicationSerializer(serializers.ModelSerializer):
    job = JobListingSerializer(read_only=True)
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = JobApplication
        fields = ['id', 'user', 'job', 'status', 'cover_letter', 'resume_url', 'applied_at', 'updated_at']
        read_only_fields = ['id', 'applied_at', 'updated_at']
