from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages  
from .forms import CreateUserForm


def register(request):
    #xaqijinta method-ka 
    if request.method == 'POST':
        #xogta user-ka in variable lagushubo.
        form = CreateUserForm(request.POST)
        #xaqiijinta variable-ka inu maranyahay.
        if form:
            if form.is_valid():
                form.save()
                #log in user
                username= form.cleaned_data['username']
                password= form.cleaned_data['password']
                user= authenticate(request, username=username, password=password)
                if user is not None:
                    login(request, user)
                    messages.success(request, ('You Have Registered Success fully...'))
                    return redirect('weather_app:Home')
                else:
                    messages.success(request, ('Whoops!!! There was a Problem Registering, pleas try again...'))
                    return redirect('users:register')
    else:
        form = CreateUserForm()
    context = {'form':form}
    return render(request,'pages/register.html',context)


def login_view(request):
    #xaqijinta method-ka
    if request.method == 'POST':
        username= request.POST.get('username')
        password= request.POST.get('password')
        user= authenticate(request, username=username, password=password )
        if user is not None:
            login(request,user)
            messages.success(request, ('You Have login Success fully...'))
            return redirect('weather_app:Home')
        else:
            messages.success(request, ('Whoops!!! There was a error, pleas try again...'))
            return redirect('users:login')
    else:
        return render(request, 'pages/login.html')


def logout_view(request):
    logout(request)
    messages.success(request, ('You have been logaut'))
    return redirect('weather_app:Home')


