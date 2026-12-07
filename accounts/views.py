from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import RegisterForm

def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Account created. You can now log in.")
        return redirect("login")
    return render(request, "accounts/register.html", {"form": form})
