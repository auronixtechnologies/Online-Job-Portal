from rest_framework import serializers
from .models import CompanyReview
from apps.users.serializers import UserSerializer
from apps.companies.serializers import CompanyProfileSerializer


class CompanyReviewSerializer(serializers.ModelSerializer):
    reviewer = UserSerializer(read_only=True)
    company = CompanyProfileSerializer(read_only=True)
    
    class Meta:
        model = CompanyReview
        fields = ['id', 'company', 'reviewer', 'rating', 'title', 'review_text', 'work_environment', 
                  'salary_benefits', 'career_growth', 'work_life_balance', 'is_verified', 'helpful_count', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'helpful_count', 'created_at', 'updated_at']
