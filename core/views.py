
from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import (
    require_GET,
    require_http_methods,
    require_POST,
)

from .forms import ContactForm
from .constants import FAQ_ITEMS
from .models import ContactMessage


@require_GET
def home(request):
    """
    Render the GameHub homepage.
    """
    context = {
        "page_title": "GameHub | خدمات گیمینگ",
        "meta_description": (
            "GameHub؛ پلتفرم خدمات گیمینگ "
            "برای گیمرهای ایرانی."
        ),
    }

    return render(request, "core/home.html", context)


@require_GET
def about(request):
    """
    Render the about page.
    """
    context = {
        "page_title": "درباره ما | GameHub",
        "meta_description": "آشنایی با GameHub.",
    }

    return render(request, "core/about.html", context)



@require_http_methods(["GET", "POST"])
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            cleaned_data = form.cleaned_data

            # Save contact message to database
            contact_message = ContactMessage.objects.create(
                name=cleaned_data["name"],
                email=cleaned_data["email"],
                subject=cleaned_data["subject"],
                message=cleaned_data["message"],
            )

            subject = (
                f"GameHub Contact: "
                f"{contact_message.subject}"
            )

            email_message = (
                f"Name: {contact_message.name}\n"
                f"Email: {contact_message.email}\n\n"
                f"{contact_message.message}"
            )

            try:
                send_mail(
                    subject=subject,
                    message=email_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[
                        settings.CONTACT_EMAIL
                    ],
                    fail_silently=False,
                )

            except Exception:
                # The contact message is already saved.
                messages.warning(
                    request,
                    "پیام شما ثبت شد، اما ارسال ایمیل "
                    "به مدیر با مشکل مواجه شد.",
                )

            else:
                messages.success(
                    request,
                    "پیام شما با موفقیت ثبت و ارسال شد.",
                )

            return redirect("core:contact_success")

    else:
        form = ContactForm()

    context = {
        "page_title": "تماس با ما | GameHub",
        "form": form,
    }

    return render(
        request,
        "core/contact.html",
        context,
    )



@require_GET
def contact_success(request):
    """
    Render contact success page.
    """
    return render(
        request,
        "core/contact_success.html",
        {
            "page_title": "پیام ارسال شد | GameHub",
        },
    )


@require_GET
def faq(request):
    """
    Render frequently asked questions.
    """
    context = {
        "page_title": "سؤالات متداول | GameHub",
        "faq_items": FAQ_ITEMS,
    }

    return render(request, "core/faq.html", context)


@require_GET
def privacy(request):
    """
    Render privacy policy.
    """
    return render(
        request,
        "core/privacy.html",
        {
            "page_title": "حریم خصوصی | GameHub",
        },
    )


@require_GET
def terms(request):
    """
    Render terms and conditions.
    """
    return render(
        request,
        "core/terms.html",
        {
            "page_title": "قوانین و مقررات | GameHub",
        },
    )


@require_GET
def health_check(request):
    """
    Lightweight application health endpoint.
    """
    return HttpResponse("OK", content_type="text/plain")
