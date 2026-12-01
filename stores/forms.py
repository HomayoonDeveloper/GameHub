
from django import forms
from .models import Store


class StoreForm(forms.ModelForm):

    class Meta:
        model = Store

        fields = [
            "name",
            "description",
            "logo",
            "contact_email",
            "phone",
            "website",
            "province",
            "city",
            "address",
        ]

        labels = {
            "name": "نام فروشگاه",
            "description": "درباره فروشگاه",
            "logo": "لوگوی فروشگاه",
            "contact_email": "ایمیل تماس",
            "phone": "شماره تماس",
            "website": "وب‌سایت",
            "province": "استان",
            "city": "شهر",
            "address": "آدرس کامل",
        }

        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "مثلاً GameHub Store",
                "class": "stores-input",
            }),

            "description": forms.Textarea(attrs={
                "placeholder": "درباره فروشگاه و خدمات آن توضیح دهید...",
                "rows": 4,
                "class": "stores-input",
            }),

            "logo": forms.ClearableFileInput(attrs={
                "class": "stores-file-input",
                "accept": "image/png,image/jpeg,image/webp",
            }),

            "contact_email": forms.EmailInput(attrs={
                "placeholder": "stores@example.com",
                "class": "stores-input",
            }),

            "phone": forms.TextInput(attrs={
                "placeholder": "09123456789",
                "class": "stores-input",
                "dir": "ltr",
            }),

            "website": forms.URLInput(attrs={
                "placeholder": "https://example.com",
                "class": "stores-input",
                "dir": "ltr",
            }),

            "province": forms.TextInput(attrs={
                "placeholder": "مثلاً خراسان رضوی",
                "class": "stores-input",
            }),

            "city": forms.TextInput(attrs={
                "placeholder": "مثلاً مشهد",
                "class": "stores-input",
            }),

            "address": forms.Textarea(attrs={
                "placeholder": "آدرس کامل فروشگاه...",
                "rows": 3,
                "class": "stores-input",
            }),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if len(name) < 3:
            raise forms.ValidationError(
                "نام فروشگاه باید حداقل ۳ کاراکتر باشد."
            )

        return name

    def clean_phone(self):
        phone = self.cleaned_data.get("phone", "").strip()

        if phone:
            allowed = set("0123456789+-() ")
            if not all(char in allowed for char in phone):
                raise forms.ValidationError(
                    "شماره تماس معتبر نیست."
                )

        return phone

    def clean_logo(self):
        logo = self.cleaned_data.get("logo")

        if not logo:
            return logo

        max_size = 3 * 1024 * 1024

        if logo.size > max_size:
            raise forms.ValidationError(
                "حجم لوگو نباید بیشتر از ۳ مگابایت باشد."
            )

        allowed_types = {
            "image/jpeg",
            "image/png",
            "image/webp",
        }

        if logo.content_type not in allowed_types:
            raise forms.ValidationError(
                "فرمت لوگو باید JPG، PNG یا WEBP باشد."
            )

        return logo
