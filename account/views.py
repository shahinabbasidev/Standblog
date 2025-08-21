from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from account.forms import LoginForm, RegisterForm , UserEditeForm


def user_login(request):
    if request.user.is_authenticated == True:
        return redirect('home:home')

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = User.objects.get(username=form.cleaned_data.get('username'))
            login(request, user)
            return redirect('home:home')
    else:
            form = LoginForm()
    return render(request, 'account/login.html', {'form':form})


def user_register(request):
    # context = {"errors": []}
    if request.user.is_authenticated == True:
        return redirect('home:home')
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            email = form.cleaned_data.get('email')
            password1 = form.cleaned_data.get('password1')
            password2 = form.cleaned_data.get('password2')
            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            return redirect('home:home')
    else:
        form = RegisterForm()
    return render(request, "account/register.html", {'form':form})

def user_edit(request):
    user = request.user
    form = UserEditeForm(instance=user)
    if request.method == "POST":
        form = UserEditeForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
    return render(request, "account/edit_user.html", {'form':form})



def user_logout(request):
    logout(request)
    return redirect('home:home')
