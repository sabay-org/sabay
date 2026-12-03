"""
URL configuration for sabay project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib.auth import views as auth_views
from django.urls import path, reverse_lazy

from . import seeker_views, views

app_name = "members"

urlpatterns = [
    path("login/", views.login, name="login"),
    path("logout/", views.logout, name="logout"),
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="auth_logic/password_reset.html",
            email_template_name="auth_logic/password_reset_email.html",
            subject_template_name="auth_logic/password_reset_subject.txt",
            success_url=reverse_lazy("members:password_reset_done"),
        ),
        name="password_reset",
    ),
    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="auth_logic/password_reset_done.html",
        ),
        name="password_reset_done",
    ),
    path(
        "password-reset/confirm/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="auth_logic/password_reset_confirm.html",
            success_url=reverse_lazy("members:password_reset_complete"),
        ),
        name="password_reset_confirm",
    ),
    path(
        "password-reset/complete/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="auth_logic/password_reset_complete.html",
        ),
        name="password_reset_complete",
    ),
    path("api/cities/", views.city_autofill, name="city_suggestions"),
    path("toggle-availability/", views.toggle_availability, name="toggle_availability"),
    path("profile/", seeker_views.seeker_profile, name="seeker_profile"),
    path("profile/edit/", seeker_views.seeker_profile_edit, name="seeker_profile_edit"),
    path("dashboard/", seeker_views.seeker_dashboard, name="seeker_dashboard"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("admin-jobs/", views.admin_jobs, name="admin_jobs"),
    path("provider-edit", views.provider_profile_edit, name="provider_profile_edit"),
    path(
        "provider-edit/picture/upload/",
        views.add_profile_picture,
        name="add_profile_picture",
    ),
    path(
        "provider-edit/picture/remove/",
        views.remove_profile_picture,
        name="remove_profile_picture",
    ),
    path(
        "provider-edit/save/",
        views.update_provider_profile,
        name="update_provider_profile",
    ),
    path(
        "provider-edit/certificates/add/", views.add_certificate, name="add_certificate"
    ),
    path("job-response/<int:job_id>/", views.job_response, name="job_response"),
    path("jobs/<int:job_id>/request/", views.job_request, name="job_request"),
    path("jobs/<int:job_id>/cancel/", views.cancel_job, name="cancel_job"),
    path("jobs/<int:job_id>/complete/", views.complete_job, name="complete_job"),
    path(
        "jobs/<int:job_id>/dismiss_request/",
        views.dismiss_request,
        name="dismiss_request",
    ),
    path("signup/", views.signup, name="signup"),
    path(
        "signup/invite/<str:token>/",
        views.invite_signup,
        name="invite_signup",
    ),
]
