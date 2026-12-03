from django import forms
from .models import  ErpLogin , Attendance # Import the model

class ErpLoginForm(forms.ModelForm):
    class Meta:
        model = ErpLogin  # Link the form to the ErpLogin model
        fields = '__all__'  # Or specify fields like ['username', 'password'] if needed

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = '__all__'