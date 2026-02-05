from django.urls import path
from . import views

app_name = 'companies'

urlpatterns = [
    path('', views.CompanyProfileListView.as_view(), name='company-list'),
    path('<int:pk>/', views.CompanyProfileDetailView.as_view(), name='company-detail'),
    path('profile/', views.CompanyProfileView.as_view(), name='company-profile'),
]
