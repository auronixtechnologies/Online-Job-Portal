from django.urls import path
from . import views

app_name = 'applications'

urlpatterns = [
    path('', views.JobApplicationListView.as_view(), name='application-list'),
    path('<int:pk>/', views.JobApplicationDetailView.as_view(), name='application-detail'),
    path('job/<int:job_id>/apply/', views.ApplyForJobView.as_view(), name='apply-job'),
]
