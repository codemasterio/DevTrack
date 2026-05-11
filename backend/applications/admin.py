from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'role', 'status', 'user', 'applied_date', 'created_at')
    list_filter = ('status', 'applied_date', 'created_at')
    search_fields = ('company_name', 'role', 'user__email', 'user__username')
    date_hierarchy = 'applied_date'
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Application Details', {
            'fields': ('user', 'company_name', 'role', 'status', 'applied_date')
        }),
        ('Additional Information', {
            'fields': ('notes',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at')
