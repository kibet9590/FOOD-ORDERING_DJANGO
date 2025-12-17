# accounts/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.views.decorators.http import require_http_methods
from .forms import RegistrationForm, ProfileForm
from django.contrib.auth.models import User

# API imports (optional)
from rest_framework import viewsets
from .serializers import UserSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

# ---- Template views ----

@require_http_methods(["GET", "POST"])
def register_view(request):
    """
    Show registration form and create user.
    """
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data.get("email", "")
            user.first_name = form.cleaned_data.get("first_name", "")
            user.last_name = form.cleaned_data.get("last_name", "")
            user.save()
            # Profile created via signal
            login(request, user)
            messages.success(request, "Registration successful. Welcome!")
            return redirect("menu:menu")
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = RegistrationForm()
    return render(request, "accounts/register.html", {"form": form})

@require_http_methods(["GET", "POST"])
def login_view(request):
    """
    Login view using Django's AuthenticationForm.
    """
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect("menu:menu")
        else:
            messages.error(request, "Invalid credentials.")
    else:
        form = AuthenticationForm()
    return render(request, "accounts/login.html", {"form": form})

def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("menu:menu")

@login_required
@require_http_methods(["GET", "POST"])
def profile_view(request):
    """
    Show & update user's profile. Updates both User and UserProfile.
    """
    user = request.user
    profile = user.profile
    if request.method == "POST":
        # Update basic user fields
        user.first_name = request.POST.get("first_name", user.first_name)
        user.last_name = request.POST.get("last_name", user.last_name)
        user.email = request.POST.get("email", user.email)
        user.save()

        # Update profile fields via form
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("accounts:profile")
        else:
            messages.error(request, "Fix errors below.")
    else:
        form = ProfileForm(instance=profile)

    return render(request, "accounts/profile.html", {"user_obj": user, "form": form})
