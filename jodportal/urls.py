"""
URL configuration for jodportal project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.contrib import admin
from django.urls import path
from jobs import views as job_views
from accounts import views as account_views
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/', account_views.signup, name='signup'),
    path('login/', account_views.userlogin.as_view(), name='login'),
    path('logout/', account_views.userlogout.as_view(), name='logout'),
    path('', job_views.joblist, name='job_list'),
    path('job/<int:pk>/', job_views.jobdetail, name='job_detail'),
    path('job/create/', job_views.createjob, name='create_job'),
    path('job/notifications/', job_views.my_notifi, name='my_notifi'),
    path('job/<int:pk>/update/', job_views.updatejob, name='update_job'),
    path('job/<int:pk>/delete/', job_views.deletejob, name='delete_job'),
    path('job/<int:pk>/apply/', job_views.applyjob, name='apply_job'),
    path('my-jobs/', job_views.myjobs, name='my_jobs'),
    path(
    'job/notifications/delete/<int:pk>/',
    job_views.delete_notification,
    name='delete_notification'
    ),
    path('my-applications/', job_views.myapplications, name='my_applications'),
    path('forgot-password/', auth_views.PasswordResetView.as_view(
    template_name='forgot_password.html',
    email_template_name='password_reset_email.html',
    success_url='/password-reset-sent/'
    ), name='password_reset'),
    path('password-reset-sent/', auth_views.PasswordResetDoneView.as_view(
    template_name='password_reset_done.html'
    ), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
    template_name='password_reset_confirm.html',
    success_url='/password-reset-complete/'
    ), name='password_reset_confirm'),
    path('password-reset-complete/', auth_views.PasswordResetCompleteView.as_view(
    template_name='password_reset_complete.html'
    ), name='password_reset_complete'),
    path('account/<int:pk>/del_acct/', account_views.del_acct, name='del_acct'),
    path('job/empprofile/', job_views.empprofile, name='empprofile'),
    path('job/viewprofile/', job_views.viewprofile, name='viewprofile'),
    path('job/seeprofile/', job_views.seeprofile, name='seeprofile'),
    path('job/seeviewpro/', job_views.seeviewpro, name='seeviewpro'),
    path('job/<int:pk>/job_applied/', job_views.job_applied, name='job_applied'),
    path(
    'application/<int:pk>/status/',
    job_views.updatestatus,
    name='updatestatus'
    ),
    path(
    'job/<int:pk>/save/',
    job_views.save_job,
    name='save_job'),
    path('saved-jobs/',
    job_views.saved_jobs,
    name='saved_jobs'
),
]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )