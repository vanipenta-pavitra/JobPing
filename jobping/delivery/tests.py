from django.contrib.auth.models import User
from django.test import TestCase
from .models import Customer, JobApplication, JobNotification


class JobPingTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('asha', password='Str0ng!pass9')
        Customer.objects.create(user=self.user, name='asha', email='a@b.com', phone='9999999999')
        self.job = JobNotification.objects.create(job_title='Developer', company_name='Acme')

    def test_public_pages(self):
        for url in ['/', '/open_signin', '/open_signup']:
            self.assertEqual(self.client.get(url).status_code, 200)

    def test_seeker_can_apply_but_not_administer(self):
        self.client.login(username='asha', password='Str0ng!pass9')
        for url in ['/job_seeker_home/', f'/job_details/{self.job.id}/', '/saved_jobs/']:
            self.assertEqual(self.client.get(url).status_code, 200)
        self.client.post(f'/apply_job/{self.job.id}/')
        self.assertEqual(JobApplication.objects.count(), 1)
        self.assertEqual(self.client.get('/application_history/').status_code, 200)
        self.assertEqual(self.client.get('/admin_home').status_code, 302)

    def test_admin_pages(self):
        User.objects.create_user('boss', password='x', is_staff=True)
        self.client.login(username='boss', password='x')
        for url in ['/admin_home', '/show_job', '/open_add_job', f'/open_update_job/{self.job.id}',
                    f'/manage_openings/{self.job.id}/', '/view_applications/']:
            self.assertEqual(self.client.get(url).status_code, 200)