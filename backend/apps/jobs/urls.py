from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('', views.JobListingListView.as_view(), name='job-list'),
    path('<int:pk>/', views.JobListingDetailView.as_view(), name='job-detail'),
    path('saved/', views.SavedJobListView.as_view(), name='saved-jobs'),
    path('<int:pk>/save/', views.SaveJobView.as_view(), name='save-job'),
]
