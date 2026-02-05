from django.urls import path
from . import views

app_name = 'notifications'

urlpatterns = [
    path('', views.NotificationListView.as_view(), name='notification-list'),
    path('<int:pk>/read/', views.MarkNotificationReadView.as_view(), name='mark-read'),
    path('alerts/', views.JobAlertListView.as_view(), name='job-alerts'),
]
