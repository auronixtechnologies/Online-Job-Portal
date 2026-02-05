from django.db import models
from django.contrib.auth import get_user_model
from apps.companies.models import CompanyProfile
from django.core.validators import MinValueValidator, MaxValueValidator

User = get_user_model()


class CompanyReview(models.Model):
    """Reviews and ratings for companies"""
    
    company = models.ForeignKey(CompanyProfile, on_delete=models.CASCADE, related_name='reviews')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='company_reviews')
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    title = models.CharField(max_length=200)
    review_text = models.TextField()
    work_environment = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], null=True)
    salary_benefits = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], null=True)
    career_growth = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], null=True)
    work_life_balance = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], null=True)
    is_verified = models.BooleanField(default=False)
    helpful_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['company', 'reviewer']
        ordering = ['-helpful_count', '-created_at']
        indexes = [
            models.Index(fields=['company', 'rating']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"Review of {self.company.name} by {self.reviewer.username}"
