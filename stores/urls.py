
from django.urls import path

from . import views

app_name = "stores"

urlpatterns = [
    path(
        "create/",
        views.store_create,
        name="create",
    ),

    path(
        "my-stores/",
        views.my_stores,
        name="my_stores",
    ),

    path(
        "<slug:slug>/edit/",
        views.store_edit,
        name="edit",
    ),

    path(
        "<slug:slug>/",
        views.store_detail,
        name="detail",
    ),
]
