from django.contrib import admin
from .models import Category, Company, Job, JobApplication


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('job_id', 'job_title', 'company', 'category', 'job_location', 'job_salary')
    search_fields = ('job_title', 'job_location', 'job_description', 'company__company_name')
    list_filter = ('category', 'company')


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('company_id', 'company_name', 'company_location', 'company_email')
    search_fields = ('company_name', 'company_location', 'company_email')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category_id', 'category_name')
    search_fields = ('category_name',)


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'job_id', 'status', 'applied_at')
    list_filter = ('status', 'applied_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('applied_at',)
