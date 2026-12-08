from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render


def member_login(request):
    if request.user.is_authenticated:
        return redirect("lounge_dashboard")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            next_url = request.GET.get("next") or "lounge_dashboard"
            return redirect(next_url)

        messages.error(request, "Invalid username or password. Please try again.")

    return render(request, "lounge/member_login.html")


@login_required
def lounge_dashboard(request):
    return render(request, "lounge/lounge_dashboard.html")


def member_logout(request):
    logout(request)
    return redirect("login")