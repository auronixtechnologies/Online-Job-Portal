from rest_framework import serializers
from .models import CompanyProfile
from apps.users.serializers import UserSerializer


class CompanyProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = CompanyProfile
        fields = ['id', 'user', 'name', 'description', 'industry', 'website', 'phone', 'email', 
                  'logo', 'cover_image', 'company_size', 'location', 'founded_year', 'is_verified', 
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
