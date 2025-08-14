from django import forms
from django.contrib.auth.models import User


class RegisterForm(forms.ModelForm): # we are using model because we want to store password (not form which just accepts data without storing)
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")

    class Meta:
        model = User
        fields = ['username', 'password', 'password_confirm']
        # Notice that we did not put username at the RegisterForm, django does it automatically

    def clean(self):
        cleaned_data = super().clean() # super().clean() returns a dictionary containing the validated form inputs
        password = cleaned_data.get('password') # get the value of the password field from the cleaned data dictionary, if it is not filled, it will return None
        password_confirm = cleaned_data.get('password_confirm') # get the password_confirm the user entered
        # Check if the passwords match
        if password and password_confirm and password != password_confirm: # check that both fields were filled and if they are not equal
            raise forms.ValidationError("Passwords do not match!") # raise an error
        return cleaned_data
