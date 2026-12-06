from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from .form import costomuserforms
from django.contrib.auth.decorators import login_required
from .models import costomuser
from django.contrib import messages


def signup(request):
    if request.method=='POST':
        form=costomuserforms(request.POST)
        if form.is_valid():
            user=form.save()
            login(request, user)
            return redirect('job_list')
    else:
        form=costomuserforms()
    return render(request,'signup.html',{'form':form})

class userlogin(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True


class userlogout(LogoutView):
    next_page = 'job_list'

@login_required
def del_acct(request,pk):
    selected = get_object_or_404(
        costomuser,
        pk=pk,
        username=request.user.username
    )
    if request.method=='POST':
        selected.delete()
        messages.success(request, 'account deleted successfully!')
        return redirect('signup')
    return render(request, 'del_acct.html', {
        'acc': selected
    })