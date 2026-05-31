from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


INPUT_CLASS = (
    'w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm '
    'text-slate-800 shadow-sm outline-none transition focus:border-brand-500 '
    'focus:ring-2 focus:ring-brand-200'
)
CHECKBOX_CLASS = (
    'h-4 w-4 rounded border-slate-300 text-brand-600 focus:ring-brand-500'
)


class UserCreateForm(UserCreationForm):
    """Form for creating a new user with all profile fields."""

    class Meta:
        model = User
        fields = (
            'email', 'name', 'avatar',
            'bio', 'phone', 'date_of_birth', 'website',
        )
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'bio': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': INPUT_CLASS})


class UserUpdateForm(forms.ModelForm):
    """Form for updating an existing user's profile."""

    class Meta:
        model = User
        fields = (
            'email', 'name', 'avatar',
            'bio', 'phone', 'date_of_birth', 'website',
            'is_active',
        )
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'bio': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': CHECKBOX_CLASS})
            else:
                field.widget.attrs.update({'class': INPUT_CLASS})
