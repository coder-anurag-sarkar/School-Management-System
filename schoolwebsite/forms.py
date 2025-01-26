from django import forms
from .models import ErpLogin  # Import the model

class ErpLoginForm(forms.ModelForm):
    class Meta:
        model = ErpLogin  # Link the form to the ErpLogin model
        fields = ['userid', 'password', 'image']  # Fields to include in the form