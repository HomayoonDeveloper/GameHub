from django.contrib import admin
from .models import Store


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "owner",
        "city",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "province",
        "city",
        "created_at",
    )

    search_fields = (
        "name",
        "owner__email",
        "contact_email",
        "phone",
    )

    readonly_fields = (
        "slug",
        "created_at",
        "updated_at",
    )

    list_editable = (
        "status",
    )

    ordering = ("-created_at",)

    list_per_page = 25
