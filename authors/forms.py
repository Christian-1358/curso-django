from django import forms
from django.contrib.auth.models import User

class RegisterForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'password'
        ]
        #exclude = ['first_name ']
        labels = {
            'username': 'Username', #texto que aparece do lado do campo 
            'first_name': 'First_name',
            'last_name': 'Last_name',
            'email': 'Email',
            'password': 'Password'
        }

        help_texts = {
            'email': 'The e-mail must be valid'
        }
        error_messages = {
            'username': {
                'required': 'This field must not be empty',
                #'invalid': 'This field is invalid',
            }
        }
        widgets = {  
            'first_name': forms.TextInput(attrs={
                'placeholder': 'Type your username here',
                'class': 'input text-input '
            }),
            'password': forms.PasswordInput(attrs={
                'placeholder': 'Type your passwor   d here'
            })
        }