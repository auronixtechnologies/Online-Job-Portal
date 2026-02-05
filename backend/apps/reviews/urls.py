from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('company/<int:company_id>/', views.CompanyReviewListView.as_view(), name='company-reviews'),
    path('<int:pk>/', views.CompanyReviewDetailView.as_view(), name='review-detail'),
    path('company/<int:company_id>/create/', views.CreateReviewView.as_view(), name='create-review'),
]
