from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import CompanyProfile
from .serializers import CompanyProfileSerializer


class CompanyProfileListView(generics.ListAPIView):
    """List all company profiles"""
    queryset = CompanyProfile.objects.filter(is_verified=True)
    serializer_class = CompanyProfileSerializer
    permission_classes = [AllowAny]
    search_fields = ['name', 'description', 'industry']


class CompanyProfileDetailView(generics.RetrieveAPIView):
    """Get company profile details"""
    queryset = CompanyProfile.objects.all()
    serializer_class = CompanyProfileSerializer
    permission_classes = [AllowAny]


class CompanyProfileView(APIView):
    """Manage company profile for current employer"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        try:
            profile = CompanyProfile.objects.get(user=request.user)
            serializer = CompanyProfileSerializer(profile)
            return Response(serializer.data)
        except CompanyProfile.DoesNotExist:
            return Response({'error': 'Company profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    def put(self, request):
        try:
            profile = CompanyProfile.objects.get(user=request.user)
            serializer = CompanyProfileSerializer(profile, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except CompanyProfile.DoesNotExist:
            return Response({'error': 'Company profile not found'}, status=status.HTTP_404_NOT_FOUND)
