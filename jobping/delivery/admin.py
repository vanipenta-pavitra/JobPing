from django.contrib import admin
from .models import Customer, JobNotification, JobApplication, JobOpening, SavedJob

admin.site.register([Customer, JobNotification, JobApplication, JobOpening, SavedJob])