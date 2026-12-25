from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import redirect, render, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST
from .forms import JobForm
from .models import Customer, JobNotification, JobApplication, JobOpening, SavedJob

admin_required = user_passes_test(lambda u: u.is_staff, login_url='open_signin')


# ---------- Home, signup, signin, signout ----------
def index(request):
    return render(request, 'delivery/index.html')


def open_signup(request):
    return render(request, 'delivery/signup.html')


def signup(request):
    if request.method != "POST":
        return redirect('open_signup')

    name = request.POST.get('name', '').strip()
    password = request.POST.get('password', '')

    if not name or '/' in name:
        messages.error(request, "Enter a valid username.")
        return redirect('open_signup')
    if User.objects.filter(username__iexact=name).exists() or Customer.objects.filter(name__iexact=name).exists():
        messages.error(request, "That username is already taken.")
        return redirect('open_signup')
    try:
        validate_password(password, User(username=name))
    except ValidationError as error:
        messages.error(request, " ".join(error.messages))
        return redirect('open_signup')

    email = request.POST.get('email', '')
    user = User.objects.create_user(username=name, email=email, password=password)
    Customer.objects.create(
        user=user, name=name, email=email,
        phone=request.POST.get('phone', ''),
        address=request.POST.get('address', ''),
    )
    messages.success(request, "Account created. Please sign in.")
    return redirect('open_signin')


def open_signin(request):
    return render(request, 'delivery/signin.html')


def signin(request):
    if request.method == 'POST':
        user = authenticate(request, username=request.POST.get('name'),
                            password=request.POST.get('password'))
        if user is None:
            messages.error(request, "Wrong username or password.")
            return redirect('open_signin')
        login(request, user)
        return redirect('admin_home' if user.is_staff else 'job_seeker_home')
    return redirect('open_signin')


def signout(request):
    logout(request)
    return redirect('open_signin')


# ---------- Admin: jobs ----------
@admin_required
def admin_home(request):
    return render(request, 'delivery/admin_home.html', {
        'job_count': JobNotification.objects.count(),
        'application_count': JobApplication.objects.count(),
    })


def save_job_form(request, job=None):
    form = JobForm(request.POST or None, instance=job)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Job saved.")
        return redirect('show_job')
    return render(request, 'delivery/job_form.html', {'form': form, 'job': job})


@admin_required
def open_add_job(request):
    return save_job_form(request)


@admin_required
def add_job(request):
    return save_job_form(request)


@admin_required
def show_job(request):
    return render(request, 'delivery/show_job.html', {'jobList': JobNotification.objects.all()})


@admin_required
def open_update_job(request, job_id):
    return save_job_form(request, get_object_or_404(JobNotification, id=job_id))


@admin_required
def update_job(request, job_id):
    return save_job_form(request, get_object_or_404(JobNotification, id=job_id))


@admin_required
@require_POST
def delete_job(request, job_id):
    get_object_or_404(JobNotification, id=job_id).delete()
    return redirect('show_job')


# ---------- Admin: openings and applications ----------
@admin_required
def open_manage_openings(request, job_id):
    job = get_object_or_404(JobNotification, id=job_id)
    return render(request, 'delivery/manage_openings.html', {
        'job': job,
        'openingList': job.openings.all(),
        'applications': job.applications.select_related('applicant').order_by('-applied_at'),
    })


@admin_required
def add_job_opening(request, job_id):
    job = get_object_or_404(JobNotification, id=job_id)
    if request.method == 'POST':
        JobOpening.objects.create(
            job=job,
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            base_package=request.POST.get('base_package') or 0,
            remote_friendly=request.POST.get('remote_friendly') == 'on',
            picture=request.POST.get('picture') or job.company_logo,
        )
    return redirect('open_manage_openings', job_id=job.id)


@admin_required
def view_applications(request, job_id=None):
    applications = JobApplication.objects.select_related('job', 'applicant').order_by('-applied_at')
    job = None
    if job_id:
        job = get_object_or_404(JobNotification, id=job_id)
        applications = applications.filter(job=job)
    return render(request, 'delivery/view_applications.html', {'applications': applications, 'job': job})


# ---------- Job seeker ----------
def current_customer(request):
    return get_object_or_404(Customer, user=request.user)


def is_open(job):
    deadline = job.application_deadline
    return job.job_status == 'Active' and (deadline is None or deadline >= timezone.localdate())


def go_back(request, fallback):
    return redirect(request.META.get('HTTP_REFERER') or fallback)


@login_required
def job_seeker_home(request):
    customer = current_customer(request)
    keys = ['q', 'location', 'skills', 'experience', 'employment_type']
    values = {key: request.GET.get(key, '').strip() for key in keys}
    if values['employment_type'] == 'All':
        values['employment_type'] = ''

    jobs = JobNotification.objects.all()
    if values['q']:
        jobs = jobs.filter(Q(job_title__icontains=values['q']) | Q(company_name__icontains=values['q']))
    lookups = {
        'location': 'job_location__icontains',
        'skills': 'required_skills__icontains',
        'experience': 'experience_required__icontains',
        'employment_type': 'employment_type',
    }
    for key, lookup in lookups.items():
        if values[key]:
            jobs = jobs.filter(**{lookup: values[key]})

    return render(request, 'delivery/jobseeker_home.html', {
        'username': request.user.username,
        'jobs': Paginator(jobs, 10).get_page(request.GET.get('page')),
        'saved_job_ids': list(customer.saved_entries.values_list('job_id', flat=True)),
        'applied_job_ids': list(customer.applications.values_list('job_id', flat=True)),
        **values,
    })


@login_required
def job_details(request, job_id):
    job = get_object_or_404(JobNotification, id=job_id)
    customer = current_customer(request)
    return render(request, 'delivery/view_details.html', {
        'job': job,
        'username': request.user.username,
        'itemList': job.openings.all(),
        'is_saved': customer.saved_entries.filter(job=job).exists(),
        'is_applied': customer.applications.filter(job=job).exists(),
        'can_apply': is_open(job),
    })


@login_required
@require_POST
def save_job(request, job_id):
    job = get_object_or_404(JobNotification, id=job_id)
    SavedJob.objects.get_or_create(customer=current_customer(request), job=job)
    return go_back(request, 'job_seeker_home')


@login_required
def saved_jobs(request):
    entries = current_customer(request).saved_entries.select_related('job')
    return render(request, 'delivery/saved_jobs.html', {
        'username': request.user.username, 'saved_entries': entries})


@login_required
@require_POST
def remove_saved_job(request, entry_id):
    current_customer(request).saved_entries.filter(id=entry_id).delete()
    return redirect('saved_jobs')


@login_required
@require_POST
def apply_job(request, job_id):
    job = get_object_or_404(JobNotification, id=job_id)
    if not is_open(job):
        messages.error(request, "Applications for this job are closed.")
        return go_back(request, 'job_seeker_home')
    JobApplication.objects.get_or_create(job=job, applicant=current_customer(request))
    return redirect('application_history')


@login_required
@require_POST
def submit_application(request):
    customer = current_customer(request)
    for entry in customer.saved_entries.select_related('job'):
        if is_open(entry.job):
            JobApplication.objects.get_or_create(job=entry.job, applicant=customer)
    return redirect('application_history')


@login_required
def application_history(request):
    applications = current_customer(request).applications.select_related('job').order_by('-applied_at')
    return render(request, 'delivery/application_history.html', {
        'username': request.user.username, 'applications': applications})


@login_required
@require_POST
def withdraw_application(request, job_id):
    current_customer(request).applications.filter(job_id=job_id).delete()
    return go_back(request, 'application_history')