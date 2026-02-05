from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from .models import JobApplication
from .serializers import JobApplicationSerializer
from apps.jobs.models import JobListing


class JobApplicationListView(generics.ListAPIView):
    """List all applications"""
    serializer_class = JobApplicationSerializer
    permission_classes = [AllowAny]
    filterset_fields = ['status', 'job']
    
    def get_queryset(self):
        return JobApplication.objects.all()


class JobApplicationDetailView(generics.RetrieveUpdateAPIView):
    """Retrieve and update application"""
    queryset = JobApplication.objects.all()
    serializer_class = JobApplicationSerializer
    permission_classes = [IsAuthenticated]


class ApplyForJobView(APIView):
    """Apply for a job"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request, job_id):
        try:
            job = JobListing.objects.get(pk=job_id)
            application, created = JobApplication.objects.get_or_create(
                user=request.user,
                job=job,
                defaults={
                    'cover_letter': request.data.get('cover_letter', ''),
                    'resume_url': request.data.get('resume_url', ''),
                }
            )
            if created:
                return Response(
                    {'message': 'Application submitted successfully', 'application': JobApplicationSerializer(application).data},
                    status=status.HTTP_201_CREATED
                )
            else:
                return Response({'error': 'Already applied for this job'}, status=status.HTTP_400_BAD_REQUEST)
        except JobListing.DoesNotExist:
            return Response({'error': 'Job not found'}, status=status.HTTP_404_NOT_FOUND)
