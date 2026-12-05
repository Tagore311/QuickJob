from django.conf import settings
from django.db import models


class Company(models.Model):
    company_id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=50, null=True, blank=True)
    company_email = models.EmailField(max_length=50, unique=True, null=True, blank=True)
    company_location = models.CharField(max_length=50, null=True, blank=True)
    company_website = models.URLField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'company'
        managed = False
        ordering = ['company_name']

    def __str__(self):
        return self.company_name or f'Company {self.company_id}'


class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = 'category'
        managed = False
        ordering = ['category_name']

    def __str__(self):
        return self.category_name or f'Category {self.category_id}'


class Job(models.Model):
    job_id = models.AutoField(primary_key=True)
    job_title = models.CharField(max_length=50, null=True, blank=True)
    job_description = models.TextField(null=True, blank=True)
    job_salary = models.CharField(max_length=50, null=True, blank=True)
    job_location = models.CharField(max_length=50, null=True, blank=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, null=True, blank=True, db_column='company_id')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True, db_column='category_id')

    class Meta:
        db_table = 'jobs'
        managed = False
        ordering = ['-job_id']

    def __str__(self):
        return self.job_title or f'Job {self.job_id}'


class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('Submitted', 'Submitted'),
        ('Under Review', 'Under Review'),
        ('Shortlisted', 'Shortlisted'),
        ('Rejected', 'Rejected'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='job_applications')
    job_id = models.PositiveIntegerField(db_index=True)
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Submitted')

    class Meta:
        ordering = ['-applied_at']
        constraints = [models.UniqueConstraint(fields=['user', 'job_id'], name='unique_user_job_application')]

    def __str__(self):
        return f'{self.user.username} - Job #{self.job_id}'
