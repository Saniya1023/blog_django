from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Article

class RegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['first_name' , 'last_name' , 'username' , 'email' , 'password1' , 'password2']



class ArticleForm(forms.ModelForm):
    class Meta:
        model =Article
        fields= ["title" , "content" , "category" ]