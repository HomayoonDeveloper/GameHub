
import uuid

from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Store(models.Model):

    class Status(models.TextChoices):
        DRAFT = "draft", "پیش‌نویس"
        PENDING = "pending", "در انتظار تأیید"
        APPROVED = "approved", "تأیید شده"
        REJECTED = "rejected", "رد شده"
        SUSPENDED = "suspended", "تعلیق شده"

    # مالک فروشگاه
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="owned_stores",
        verbose_name="مالک فروشگاه",
    )

    # اطلاعات اصلی
    name = models.CharField(
        max_length=150,
        verbose_name="نام فروشگاه",
    )

    slug = models.SlugField(
        max_length=180,
        unique=True,
        blank=True,
        verbose_name="شناسه فروشگاه",
    )

    description = models.TextField(
        blank=True,
        verbose_name="توضیحات فروشگاه",
    )

    logo = models.ImageField(
        upload_to="stores/logos/%Y/%m/",
        blank=True,
        null=True,
        verbose_name="لوگوی فروشگاه",
    )

    # اطلاعات تماس
    contact_email = models.EmailField(
        blank=True,
        verbose_name="ایمیل تماس",
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="شماره تماس",
    )

    website = models.URLField(
        blank=True,
        verbose_name="وب‌سایت",
    )

    # موقعیت مکانی
    province = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="استان",
    )

    city = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="شهر",
    )

    address = models.TextField(
        blank=True,
        verbose_name="آدرس",
    )

    # وضعیت فروشگاه
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
        db_index=True,
        verbose_name="وضعیت فروشگاه",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاریخ ایجاد",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="آخرین به‌روزرسانی",
    )

    class Meta:
        verbose_name = "فروشگاه"
        verbose_name_plural = "فروشگاه‌ها"
        ordering = ["-created_at"]
        indexes = [
            models.Index(
                fields=["owner", "status"],
                name="store_owner_status_idx",
            ),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name) or "stores"
            unique_suffix = uuid.uuid4().hex[:8]
            self.slug = f"{base_slug}-{unique_suffix}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
