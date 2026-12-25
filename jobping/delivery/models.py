from django.contrib.auth.models import User
from django.db import models


class Customer(models.Model):
    # The password now lives, hashed, in Django's User model
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=10)
    address = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name


class JobNotification(models.Model):
    EMPLOYMENT_TYPES = (
        ('Full-Time', 'Full-Time'),
        ('Part-Time', 'Part-Time'),
        ('Internship', 'Internship'),
    )
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Closed', 'Closed'),
    )

    job_title = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200)
    job_description = models.TextField()
    job_role = models.CharField(max_length=150)
    required_skills = models.CharField(max_length=300)
    experience_required = models.CharField(max_length=100)
    job_location = models.CharField(max_length=150)
    employment_type = models.CharField(max_length=50, choices=EMPLOYMENT_TYPES, default='Full-Time')
    salary_package = models.CharField(max_length=100)
    number_of_openings = models.PositiveIntegerField(default=1)
    application_deadline = models.DateField(null=True, blank=True)
    apply_link = models.URLField(max_length=500, blank=True, default='')
    posted_date = models.DateTimeField(auto_now_add=True)
    job_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')
    company_logo = models.URLField(max_length=500, blank=True, default='https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=400&q=80')
    posted_by = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True, related_name='posted_jobs')

    class Meta:
        ordering = ['-posted_date']

    def __str__(self):
        return f"{self.job_title} at {self.company_name}"


# Model alias
Job = JobNotification


class JobApplication(models.Model):
    job = models.ForeignKey(JobNotification, on_delete=models.CASCADE, related_name='applications')
    applicant = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=50, default='Applied')
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('job', 'applicant')

    def __str__(self):
        return f"{self.applicant.name} -> {self.job.job_title}"


class JobOpening(models.Model):
    job = models.ForeignKey(JobNotification, on_delete=models.CASCADE, related_name='openings')
    title = models.CharField(max_length=200)
    description = models.TextField()
    base_package = models.PositiveIntegerField()
    remote_friendly = models.BooleanField(default=False)
    picture = models.URLField(max_length=500, blank=True, default='')

    def __str__(self):
        return f"{self.title} ({self.job.job_title})"


class SavedJob(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='saved_entries')
    job = models.ForeignKey(JobNotification, on_delete=models.CASCADE, related_name='saved_by')
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('customer', 'job')
        ordering = ['-saved_at']