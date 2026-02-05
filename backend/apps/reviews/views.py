from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import CompanyReview
from .serializers import CompanyReviewSerializer
from apps.companies.models import CompanyProfile


class CompanyReviewListView(generics.ListAPIView):
    """Get reviews for a company"""
    serializer_class = CompanyReviewSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        company_id = self.kwargs['company_id']
        return CompanyReview.objects.filter(company_id=company_id, is_verified=True)


class CompanyReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update, delete review"""
    queryset = CompanyReview.objects.all()
    serializer_class = CompanyReviewSerializer
    permission_classes = [IsAuthenticated]


class CreateReviewView(APIView):
    """Create a review for a company"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request, company_id):
        try:
            company = CompanyProfile.objects.get(pk=company_id)
            review, created = CompanyReview.objects.get_or_create(
                company=company,
                reviewer=request.user,
                defaults={
                    'rating': request.data.get('rating'),
                    'title': request.data.get('title'),
                    'review_text': request.data.get('review_text'),
                    'work_environment': request.data.get('work_environment'),
                    'salary_benefits': request.data.get('salary_benefits'),
                    'career_growth': request.data.get('career_growth'),
                    'work_life_balance': request.data.get('work_life_balance'),
                }
            )
            if created:
                return Response(
                    {'message': 'Review created successfully', 'review': CompanyReviewSerializer(review).data},
                    status=status.HTTP_201_CREATED
                )
            else:
                return Response({'error': 'You have already reviewed this company'}, status=status.HTTP_400_BAD_REQUEST)
        except CompanyProfile.DoesNotExist:
            return Response({'error': 'Company not found'}, status=status.HTTP_404_NOT_FOUND)
