from django.shortcuts import render,redirect
from authentication.forms import LoginForm
from django.contrib.auth import login,authenticate,logout
from django.http import HttpResponseRedirect


def login_page(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            return HttpResponseRedirect("thanks")
    else:
        form = LoginForm()
    return render(request,'login',{"form":form })

def logout_user(request):
    logout(request)
    return redirect('login')
