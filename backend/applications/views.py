from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Count
from .models import Application, STATUS_CHOICES
from .serializers import ApplicationSerializer, ApplicationCreateSerializer

class ApplicationListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        queryset = Application.objects.filter(user=self.request.user)
        
        # Filter by status
        status_filter = self.request.query_params.get('status', None)
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        # Search by company name
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(company_name__icontains=search)
        
        return queryset
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ApplicationCreateSerializer
        return ApplicationSerializer

class ApplicationDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Application.objects.filter(user=self.request.user)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def dashboard_stats(request):
    """Get dashboard statistics for the current user"""
    user = request.user
    applications = Application.objects.filter(user=user)
    
    total_applications = applications.count()
    status_counts = applications.values('status').annotate(count=Count('status'))
    
    # Convert to dictionary
    stats = {
        'total_applications': total_applications,
        'status_counts': {item['status']: item['count'] for item in status_counts}
    }
    
    # Add specific counts
    stats['interview_count'] = stats['status_counts'].get('Interview', 0)
    stats['offer_count'] = stats['status_counts'].get('Offer', 0)
    stats['rejected_count'] = stats['status_counts'].get('Rejected', 0)
    
    return Response(stats)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def application_choices(request):
    """Get available choices for application fields"""
    return Response({
        'status_choices': STATUS_CHOICES
    })
