from django.contrib import admin

from .models import Opportunity, SavedOpportunity, StudentProfile


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'eligible_branch',
        'eligible_year',
        'deadline',
        'posted_by',
        'is_verified',
        'created_at',
    )
    list_filter = (
        'category',
        'is_verified',
        'eligible_branch',
        'eligible_year',
        'deadline',
    )
    search_fields = (
        'title',
        'description',
        'eligible_branch',
        'eligible_year',
        'posted_by__username',
    )
    list_editable = ('is_verified',)
    readonly_fields = ('created_at',)
    date_hierarchy = 'deadline'


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'branch', 'year')
    list_filter = ('branch', 'year')
    search_fields = (
        'user__username',
        'user__email',
        'user__first_name',
        'user__last_name',
        'branch',
    )


@admin.register(SavedOpportunity)
class SavedOpportunityAdmin(admin.ModelAdmin):
    list_display = ('student', 'opportunity', 'status', 'saved_at')
    list_filter = ('status', 'opportunity__category', 'saved_at')
    search_fields = ('student__user__username', 'opportunity__title')
    list_editable = ('status',)
    readonly_fields = ('saved_at',)
