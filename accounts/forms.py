from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


User = get_user_model()


class UserRegistrationForm(UserCreationForm):

    email = forms.EmailField(
        label="Email address",
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter your email",
            "autocomplete": "email",
        })
    )

    first_name = forms.CharField(
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={
            "placeholder": "First name",
            "autocomplete": "given-name",
        })
    )

    last_name = forms.CharField(
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={
            "placeholder": "Last name",
            "autocomplete": "family-name",
        })
    )

    class Meta:
        model = User
        fields = ("email", "first_name", "last_name")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email already exists."
            )

        return email


class UserLoginForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].label = "Email address"

        self.fields["username"].widget.attrs.update({
            "placeholder": "Enter your email",
            "autocomplete": "email",
        })

        self.fields["password"].widget.attrs.update({
            "placeholder": "Enter your password",
            "autocomplete": "current-password",
        })


class ProfileUpdateForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ("first_name", "last_name")

        labels = {
            "first_name": "نام",
            "last_name": "نام خانوادگی",
        }

        widgets = {
            "first_name": forms.TextInput(attrs={
                "placeholder": "نام خود را وارد کنید",
                "autocomplete": "given-name",
            }),
            "last_name": forms.TextInput(attrs={
                "placeholder": "نام خانوادگی خود را وارد کنید",
                "autocomplete": "family-name",
            }),
        }