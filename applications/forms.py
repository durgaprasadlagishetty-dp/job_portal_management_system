from django import forms
from .models import Application

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["cover_message"]
        widgets = {"cover_message": forms.Textarea(attrs={
            "rows": 5, "placeholder": "Briefly explain why you are suitable for this role..."
        })}

class StatusForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["status"]
