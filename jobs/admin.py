from django.contrib import admin
from .models import Job

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        'company',
        'role',
        'user',
        'status',
        'deadline',
        'created_at'
    )

    list_filter = ('status', 'deadline')
    search_fields = ('company', 'role', 'user__username')
    ordering = ('-created_at',)
    list_per_page = 20

    readonly_fields = ('created_at',)

    fieldsets = (
        ("Job Info", {
            'fields': ('company', 'role', 'status', 'deadline')
        }),
        ("Owner", {
            'fields': ('user',)
        }),
        ("System", {
            'fields': ('created_at',)
        }),
    )


