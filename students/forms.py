from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'grade', 'email']
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control','placeholder':'Full name'}),
            'age': forms.NumberInput(attrs={'class':'form-control','min':1}),
            'grade': forms.Select(attrs={'class':'form-select'}),
            'email': forms.EmailInput(attrs={'class':'form-control','placeholder':'email@example.com'}),
        }
