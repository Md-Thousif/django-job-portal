from django.shortcuts import render,redirect,get_object_or_404
from .models import job,application,empform,seekerform,notification,savedjob
from django.urls import reverse_lazy
from .forms import jobforms,empprofileform,seeprofileform,resumeform
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.core.paginator import Paginator
from decimal import Decimal, InvalidOperation
from django.views.decorators.http import require_POST


def employer_required(user):
    return user.is_authenticated and user.role == 'empolyer'


def seeker_required(user):
    return user.is_authenticated and user.role == 'seeker'

def joblist(request):
    all_job=job.objects.all()
    search = request.GET.get('q', '').strip()
    location = request.GET.get('location', '').strip()
    min_salary = request.GET.get('min_salary', '').strip()


    if search:
        all_job = all_job.filter(
            Q(title__icontains=search) |
            Q(company__icontains=search) |
            Q(description__icontains=search)
        )
    if location:
        all_job = all_job.filter(
            location__icontains=location
        )


    if min_salary:
        try:
            all_job = all_job.filter(
                salary__gte=min_salary
            )
        except (ValueError, TypeError):
            min_salary = ''
    total_jobs = all_job.count()
    paginator = Paginator(all_job, 12)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    saved_job_ids = set()

    if request.user.is_authenticated and request.user.role == 'seeker':
        saved_job_ids = set(
            savedjob.objects.filter(
                user=request.user
            ).values_list('job_id', flat=True)
        )
    data = {
        'all_job': page_obj,
        'page_obj':page_obj,
        'search': search,
        'location': location,
        'min_salary': min_salary,
        'total_jobs':total_jobs,
        'saved_job_ids': saved_job_ids,
    }

    return render(request,'job_list.html',data)

def jobdetail(request, pk):
    selected_job = get_object_or_404(job, pk=pk)

    already_applied = False
    notifi=[]

    if request.user.is_authenticated:
        already_applied = application.objects.filter(
            job=selected_job,
            applicant=request.user
        ).exists()
        notifi = notification.objects.filter(
                user=request.user,
                job=selected_job
            ).order_by('-created_at')

    return render(request, 'job_detail.html', {
        'job':selected_job,
        'already_applied':already_applied,
        'no':notifi
    })


@login_required
def createjob(request):
    if not employer_required(request.user):
        raise PermissionDenied
    if request.method =='POST':
        form = jobforms(request.POST)

        if form.is_valid():
            new_job = form.save(commit=False)
            new_job.posted_by = request.user
            new_job.save()

            messages.success(request, 'Job posted successfully!')
            return redirect('my_jobs')
    else:
        form = jobforms()
    return render(request, 'job_form.html', {
        'form': form,
        'title': 'Post a Job'
    })


@login_required
def updatejob(request, pk):
    if not employer_required(request.user):
        raise PermissionDenied
    selected_job=get_object_or_404(job,pk=pk,posted_by=request.user)

    if request.method=='POST':
        form=jobforms(request.POST, instance=selected_job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job updated successfully!')
            return redirect('my_jobs')
    else:
        form=jobforms(instance=selected_job)
    return render(request,'job_form.html',{'form':form,'title':'update job'})

@login_required
def deletejob(request, pk):
    if not employer_required(request.user):
        raise PermissionDenied

    selected_job = get_object_or_404(
        job,
        pk=pk,
        posted_by=request.user
    )

    if request.method == 'POST':
        selected_job.delete()
        messages.success(request, 'Job deleted successfully!')
        return redirect('my_jobs')

    return render(request, 'job_confirmdel.html', {
        'job': selected_job
    })

@login_required
def applyjob(request, pk):
    if not seeker_required(request.user):
        raise PermissionDenied

    selected_job = get_object_or_404(job, pk=pk)

    if request.method == 'POST':
        form=resumeform(request.POST,request.FILES)
        if form.is_valid():
            application.objects.create(
                job=selected_job,
                applicant=request.user,
                resume=form.cleaned_data['resume']
            )

            return redirect('job_detail', pk=pk)

    else:
        form = resumeform()

    return render(request, 'apply.html', {
        'form': form,
        'job': selected_job
    })

@login_required
def myjobs(request):
    if not employer_required(request.user):
        raise PermissionDenied

    my_job_list = job.objects.filter(
        posted_by=request.user
    )

    return render(request, 'my_jobs.html', {
        'my_jobs': my_job_list
    })


# 8. Display applications submitted by current seeker
@login_required
def myapplications(request):
    if not seeker_required(request.user):
        raise PermissionDenied

    my_application_list = application.objects.filter(
        applicant=request.user
    ).select_related('job')

    return render(request, 'job_application.html', {
        'my_applications': my_application_list
    })
@login_required
def empprofile(request):
    if not employer_required(request.user):
        raise PermissionDenied
    profile = empform.objects.filter(user=request.user).first()
    if request.method=='POST':
        form = empprofileform(request.POST,instance=profile)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()

            return redirect('viewprofile')

    else:
        form = empprofileform(instance=profile)
    return render(request,'empprofile.html',{'form':form})

@login_required
def viewprofile(request):
    if not employer_required(request.user):
        raise PermissionDenied

    mypro = get_object_or_404(empform, user=request.user)

    return render(request, 'viewprofile.html', {'mypro': mypro})


@login_required
def seeprofile(request):
    if not seeker_required(request.user):
        raise PermissionDenied
    profile =seekerform.objects.filter(user=request.user).first()
    if request.method=='POST':
        form = seeprofileform(request.POST,request.FILES,instance=profile)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect('seeviewpro')
    else:
        form = seeprofileform(instance=profile)
    return render(request,'seeprofile.html',{'form':form})


@login_required
def seeviewpro(request):
    if not seeker_required(request.user):
        raise PermissionDenied
    mypro = get_object_or_404(seekerform, user=request.user)
    return render(request, 'seeviewpro.html', {'mypro': mypro})

@login_required
def job_applied(request, pk):
    if not employer_required(request.user):
        raise PermissionDenied
    selected_job = get_object_or_404(
        job,
        pk=pk,
        posted_by=request.user
    )
    applicants = application.objects.filter(
        job=selected_job
    ).select_related('applicant')
    return render(request, 'job_applied.html', {
        'job': selected_job,
        'applicants': applicants
    })
@login_required
def updatestatus(request,pk):
    if not employer_required(request.user):
        raise PermissionDenied
    if request.method != 'POST':
        raise PermissionDenied
    app = get_object_or_404(
        application,
        pk=pk,
        job__posted_by=request.user
    )
    status = request.POST.get('status')
    if status not in ['shortlisted', 'rejected']:
        raise PermissionDenied
    if app.status!=status:
        app.status=status
        app.save()
        if status == 'shortlisted':
            message = f'Congratulations! You have been shortlisted for {app.job.title}.'
        else:
            message = f'Your application for {app.job.title} was rejected.'
        notification.objects.create(
            user=app.applicant,
            job=app.job,
            message=message
        )
    return redirect('job_applied', pk=app.job.pk)


@login_required
@require_POST
def save_job(request, pk):
    if request.user.role != 'seeker':
        raise PermissionDenied
    selected_job = get_object_or_404(job, pk=pk)
    saved, created = savedjob.objects.get_or_create(
        user=request.user,
        job=selected_job
    )
    if created:
        messages.success(request, 'Job saved successfully!')
    else:
        saved.delete()
        messages.success(request, 'Job removed from saved jobs.')
    if request.POST.get('source') == 'saved_jobs':
        return redirect('saved_jobs')
    return redirect('job_list')


@login_required
def saved_jobs(request):
    if request.user.role != 'seeker':
        raise PermissionDenied
    my_saved_jobs = savedjob.objects.filter(
        user=request.user
    ).select_related('job')
    return render(request, 'saved_jobs.html', {
        'my_saved_jobs': my_saved_jobs
    })
@login_required
def my_notifi(request):
    notifications = notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'my_notifi.html', {
        'notifications': notifications
    })

@login_required
@require_POST
def delete_notification(request, pk):
    if request.user.role != 'seeker':
        raise PermissionDenied
    selected_notification = get_object_or_404(
        notification,
        pk=pk,
        user=request.user
    )
    selected_notification.delete()
    messages.success(request, 'Notification deleted successfully!')
    return redirect('my_notifi')