from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        label="نام",
        max_length=100,
        min_length=2,
    )

    email = forms.EmailField(
        label="ایمیل",
        max_length=254,
    )

    subject = forms.CharField(
        label="موضوع",
        max_length=150,
        min_length=3,
    )

    message = forms.CharField(
        label="پیام",
        min_length=10,
        max_length=5000,
        widget=forms.Textarea,
    )

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if not name:
            raise forms.ValidationError(
                "نام نمی‌تواند خالی باشد."
            )

        return name

    def clean_subject(self):
        subject = self.cleaned_data["subject"].strip()

        if not subject:
            raise forms.ValidationError(
                "موضوع نمی‌تواند خالی باشد."
            )

        return subject

    def clean_message(self):
        message = self.cleaned_data["message"].strip()

        if not message:
            raise forms.ValidationError(
                "پیام نمی‌تواند خالی باشد."
            )

        return message
