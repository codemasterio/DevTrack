from django.db import models
from django.conf import settings

STATUS_CHOICES = [
    ('Applied', 'Applied'),
    ('Online Assessment', 'Online Assessment'),
    ('Interview', 'Interview'),
    ('Rejected', 'Rejected'),
    ('Offer', 'Offer'),
]

class Application(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='applications'
    )
    company_name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Applied'
    )
    applied_date = models.DateField()
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.company_name} - {self.role}"
