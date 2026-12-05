from django.core.management.base import BaseCommand
from jobs.models import Category, Company, Job


class Command(BaseCommand):
    help = 'Insert sample companies, categories, and jobs only when those tables are empty.'

    def handle(self, *args, **options):
        if Job.objects.exists() or Company.objects.exists() or Category.objects.exists():
            self.stdout.write(self.style.WARNING(
                'Demo data skipped: at least one QuickJob table already contains records. No existing data was changed.'
            ))
            return

        companies = [
            Company.objects.create(company_name='TechNova Solutions', company_email='careers@technova.example', company_location='Hyderabad', company_website='https://example.com'),
            Company.objects.create(company_name='BrightByte Systems', company_email='jobs@brightbyte.example', company_location='Bengaluru', company_website='https://example.com'),
            Company.objects.create(company_name='CloudBridge Technologies', company_email='talent@cloudbridge.example', company_location='Chennai', company_website='https://example.com'),
        ]
        categories = [
            Category.objects.create(category_name='Python Developer'),
            Category.objects.create(category_name='Web Developer'),
            Category.objects.create(category_name='Data Analyst'),
        ]
        sample_jobs = [
            ('Junior Python Developer', 'Work on Python features, APIs, debugging, and database integration. Good opportunity for an entry-level developer.', '3-5 LPA', 'Hyderabad', companies[0], categories[0]),
            ('Graduate Web Developer', 'Assist with responsive web pages using HTML, CSS, JavaScript, and backend integration.', '3-4 LPA', 'Bengaluru', companies[1], categories[1]),
            ('Junior Data Analyst', 'Prepare reports, clean datasets, and write SQL queries with guidance from the analytics team.', '3-4.5 LPA', 'Chennai', companies[2], categories[2]),
            ('Python Backend Trainee', 'Support Django development, write tests, and work with relational databases.', '3-4 LPA', 'Hyderabad', companies[1], categories[0]),
        ]
        for title, description, salary, location, company, category in sample_jobs:
            Job.objects.create(job_title=title, job_description=description, job_salary=salary,
                               job_location=location, company=company, category=category)
        self.stdout.write(self.style.SUCCESS('Demo data inserted successfully.'))
