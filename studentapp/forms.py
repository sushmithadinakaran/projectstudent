from django import forms
from .models import student

class studentform(forms.ModelForm):
    class Meta:
        model=student
        fields="__all__"
        labels={
            "fname":"First Name",
            "lname":"Last Name",
            "email":"Email",
            "phone":"Phone No"
        }
        widgets={
            "fname":forms.TextInput(attrs={"class":"form-control"}),
            "lname":forms.TextInput(attrs={"class":"form-control"}),
            "email":forms.EmailInput(attrs={"class":"form-control"}),
            "phone":forms.NumberInput(attrs={"class":"form-control"}),
            "branch":forms.Select(attrs={"class":"form-control"})
        }
