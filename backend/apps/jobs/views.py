from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import JobListing, SavedJob
from .serializers import JobListingSerializer, SavedJobSerializer


class JobListingListView(generics.ListCreateAPIView):
    """List and create job listings"""
    queryset = JobListing.objects.filter(status='open')
    serializer_class = JobListingSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['job_type', 'location', 'status']
    search_fields = ['title', 'description', 'skills_required']
    ordering_fields = ['posted_at', 'salary_max']
    
    def perform_create(self, serializer):
        serializer.save(employer=self.request.user)


class JobListingDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update, delete job listings"""
    queryset = JobListing.objects.all()
    serializer_class = JobListingSerializer
    permission_classes = [AllowAny]


class SavedJobListView(generics.ListAPIView):
    """Get saved jobs for current user"""
    serializer_class = SavedJobSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return SavedJob.objects.filter(user=self.request.user)


class SaveJobView(APIView):
    """Save/Unsave a job"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request, pk):
        try:
            job = JobListing.objects.get(pk=pk)
            saved_job, created = SavedJob.objects.get_or_create(user=request.user, job=job)
            if created:
                return Response({'message': 'Job saved successfully'}, status=status.HTTP_201_CREATED)
            else:
                saved_job.delete()
                return Response({'message': 'Job removed from saved'}, status=status.HTTP_200_OK)
        except JobListing.DoesNotExist:
            return Response({'error': 'Job not found'}, status=status.HTTP_404_NOT_FOUND)
