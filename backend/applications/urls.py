from django.urls import path
from . import views

urlpatterns = [
    path('', views.ApplicationListCreateView.as_view(), name='application-list-create'),
    path('<int:pk>/', views.ApplicationDetailView.as_view(), name='application-detail'),
    path('dashboard/stats/', views.dashboard_stats, name='dashboard-stats'),
    path('choices/', views.application_choices, name='application-choices'),
]
