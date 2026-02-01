from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Profile

def register(request):
    if request.method == "POST":
        username = request.POST['username']

        if User.objects.filter(username=username).exists():
            messages.error(request, "User already registered. Please login.")
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            password=request.POST['password']
        )
        Profile.objects.create(user=user, role=request.POST['role'])

        messages.success(request, "Successfully registered. Please login.")
        return redirect('login')

    return render(request, 'register.html')


def user_login(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('menu')
        messages.error(request, "Invalid credentials")
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')
