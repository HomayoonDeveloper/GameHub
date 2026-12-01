from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import StoreForm
from .models import Store


@login_required
def store_create(request):

    if request.method == "POST":
        form = StoreForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():
            store = form.save(commit=False)


            store.owner = request.user

            store.status = Store.Status.PENDING

            store.save()

            messages.success(
                request,
                "فروشگاه شما با موفقیت ثبت شد و در انتظار تأیید مدیریت است."
            )

            return redirect(
                "stores:my_stores"
            )

    else:
        form = StoreForm()

    return render(
        request,
        "stores/store_form.html",
        {
            "form": form,
            "page_title": "ثبت فروشگاه جدید",
            "submit_text": "ثبت فروشگاه",
            "is_edit": False,
        }
    )


@login_required
def my_stores(request):

    stores = Store.objects.filter(
        owner=request.user
    )

    return render(
        request,
        "stores/store_list.html",
        {
            "stores": stores,
        }
    )


@login_required
def store_edit(request, slug):

    store = get_object_or_404(
        Store,
        slug=slug,
        owner=request.user,
    )

    if request.method == "POST":
        form = StoreForm(
            request.POST,
            request.FILES,
            instance=store,
        )

        if form.is_valid():
            updated_store = form.save(commit=False)


            if store.status == Store.Status.APPROVED:
                updated_store.status = Store.Status.PENDING

            updated_store.save()

            messages.success(
                request,
                "اطلاعات فروشگاه با موفقیت به‌روزرسانی شد."
            )

            return redirect(
                "stores:my_stores"
            )

    else:
        form = StoreForm(instance=store)

    return render(
        request,
        "stores/store_form.html",
        {
            "form": form,
            "stores": store,
            "page_title": "ویرایش فروشگاه",
            "submit_text": "ذخیره تغییرات",
            "is_edit": True,
        }
    )


def store_detail(request, slug):

    store = get_object_or_404(
        Store,
        slug=slug,
    )


    if store.status != Store.Status.APPROVED:
        if not request.user.is_authenticated:
            from django.http import Http404
            raise Http404

        if request.user.pk != store.owner_id:
            from django.http import Http404
            raise Http404

    return render(
        request,
        "stores/store_detail.html",
        {
            "stores": store,
        }
    )

