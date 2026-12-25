from django import forms
from .models import JobNotification


class JobForm(forms.ModelForm):
    class Meta:
        model = JobNotification
        exclude = ['posted_by']
        widgets = {
            'application_deadline': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'job_description': forms.Textarea(attrs={'rows': 5}),
        }