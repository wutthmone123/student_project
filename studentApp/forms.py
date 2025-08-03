from django import forms
from .models import studentApp

class StudentForm(forms.ModelForm):
    class Meta:
        model = studentApp
        fields = ['name', 'email', 'gender', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Student Name......'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter Student Email......'}),
            'gender': forms.Select(attrs={'class': 'form-select','placeholder':'Choose gender'}),
            # 'gender': forms.Select(attrs={'class': 'form-select'}, choices=studentApp.GENDER_CHOICES),

            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Student Phone........'}),
        }
    