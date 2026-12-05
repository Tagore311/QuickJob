from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Category, Company, Job, JobApplication


class JobPortalPageTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.company = Company.objects.create(company_name='Test Company', company_email='test@quickjob.example', company_location='Hyderabad', company_website='https://example.com')
        cls.category = Category.objects.create(category_name='Python Developer')
        cls.job = Job.objects.create(job_title='Junior Python Developer', job_description='Build Python applications.', job_salary='3-5 LPA', job_location='Hyderabad', company=cls.company, category=cls.category)

    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Junior Python Developer')

    def test_job_list_page_loads(self):
        response = self.client.get(reverse('job_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Junior Python Developer')

    def test_job_search(self):
        response = self.client.get(reverse('job_list'), {'q': 'Python'})
        self.assertContains(response, 'Junior Python Developer')

    def test_job_detail_loads(self):
        response = self.client.get(reverse('job_detail', args=[self.job.job_id]))
        self.assertEqual(response.status_code, 200)

    def test_application_requires_login(self):
        response = self.client.post(reverse('apply_job', args=[self.job.job_id]))
        self.assertEqual(response.status_code, 302)

    def test_logged_in_user_can_apply_once(self):
        user = User.objects.create_user(username='applicant', password='StrongPass123!')
        self.client.login(username='applicant', password='StrongPass123!')
        response = self.client.post(reverse('apply_job', args=[self.job.job_id]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(JobApplication.objects.filter(user=user, job_id=self.job.job_id).count(), 1)
