from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path('open_signup', views.open_signup, name="open_signup"),
    path('signup', views.signup, name="signup"),
    path('open_signin', views.open_signin, name="open_signin"),
    path('signin', views.signin, name="signin"),
    path('signout', views.signout, name="signout"),

    path('admin_home', views.admin_home, name="admin_home"),
    path('open_add_job', views.open_add_job, name="open_add_job"),
    path('add_job', views.add_job, name="add_job"),
    path('show_job', views.show_job, name="show_job"),
    path('open_update_job/<int:job_id>', views.open_update_job, name="open_update_job"),
    path('update_job/<int:job_id>', views.update_job, name="update_job"),
    path('job/<int:job_id>/delete/', views.delete_job, name='delete_job'),

    path('manage_openings/<int:job_id>/', views.open_manage_openings, name='open_manage_openings'),
    path('manage_openings/<int:job_id>/add_opening/', views.add_job_opening, name='add_job_opening'),
    path('view_applications/', views.view_applications, name='view_applications'),
    path('view_applications/<int:job_id>/', views.view_applications, name='job_applications'),

    path('job_seeker_home/', views.job_seeker_home, name="job_seeker_home"),
    path('job_details/<int:job_id>/', views.job_details, name="job_details"),
    path('save_job/<int:job_id>/', views.save_job, name="save_job"),
    path('saved_jobs/', views.saved_jobs, name="saved_jobs"),
    path('remove_saved_job/<int:entry_id>/', views.remove_saved_job, name="remove_saved_job"),
    path('apply_job/<int:job_id>/', views.apply_job, name="apply_job"),
    path('submit_application/', views.submit_application, name="submit_application"),
    path('application_history/', views.application_history, name="application_history"),
    path('withdraw_application/<int:job_id>/', views.withdraw_application, name="withdraw_application"),
]