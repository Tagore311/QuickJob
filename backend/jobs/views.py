from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Category, Job, JobApplication


def home(request):
    featured_jobs = Job.objects.select_related('company', 'category').all()[:6]
    return render(request, 'jobs/home.html', {'featured_jobs': featured_jobs})


def job_list(request):
    jobs = Job.objects.select_related('company', 'category').all()
    keyword = request.GET.get('q', '').strip()
    location = request.GET.get('location', '').strip()
    category_id = request.GET.get('category', '').strip()

    if keyword:
        jobs = jobs.filter(Q(job_title__icontains=keyword) | Q(job_description__icontains=keyword))
    if location:
        jobs = jobs.filter(job_location__icontains=location)
    if category_id.isdigit():
        jobs = jobs.filter(category_id=int(category_id))

    return render(request, 'jobs/job_list.html', {
        'jobs': jobs,
        'categories': Category.objects.all(),
        'q': keyword,
        'location': location,
        'selected_category': category_id,
    })


def job_detail(request, job_id):
    job = get_object_or_404(Job.objects.select_related('company', 'category'), job_id=job_id)
    already_applied = request.user.is_authenticated and JobApplication.objects.filter(user=request.user, job_id=job.job_id).exists()
    return render(request, 'jobs/job_detail.html', {'job': job, 'already_applied': already_applied})


@login_required
@require_POST
def apply_job(request, job_id):
    get_object_or_404(Job, job_id=job_id)
    try:
        JobApplication.objects.create(user=request.user, job_id=job_id)
        messages.success(request, 'Your application was submitted successfully.')
    except IntegrityError:
        messages.info(request, 'You have already applied for this job.')
    return redirect('my_applications')


@login_required
def my_applications(request):
    applications = request.user.job_applications.all()
    job_ids = [application.job_id for application in applications]
    jobs_by_id = {
        job.job_id: job
        for job in Job.objects.filter(job_id__in=job_ids).select_related('company')
    }
    rows = [{'application': application, 'job': jobs_by_id.get(application.job_id)} for application in applications]
    return render(request, 'jobs/my_applications.html', {'application_rows': rows})
