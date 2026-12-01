from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import (
    UserRegistrationForm,
    UserLoginForm,
    ProfileUpdateForm,
)


class RegisterView(CreateView):

    form_class = UserRegistrationForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("accounts:login")


class LoginView(auth_views.LoginView):

    template_name = "accounts/login.html"
    authentication_form = UserLoginForm
    redirect_authenticated_user = True


class LogoutView(auth_views.LogoutView):

    next_page = reverse_lazy("accounts:login")


@login_required
def profile(request):

    return render(
        request,
        "accounts/profile.html"
    )


@login_required
def edit_profile(request):

    if request.method == "POST":
        form = ProfileUpdateForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "اطلاعات پروفایل با موفقیت به‌روزرسانی شد."
            )

            return redirect("accounts:profile")

        messages.error(
            request,
            "لطفاً خطاهای فرم را بررسی کنید."
        )

    else:
        form = ProfileUpdateForm(
            instance=request.user
        )

    return render(
        request,
        "accounts/edit_profile.html",
        {"form": form}
    )