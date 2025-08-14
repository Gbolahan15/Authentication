# To handle views and redirects
from django.shortcuts import render, redirect
# To Import auth functions form Django
from django.contrib.auth import authenticate, login, logout
# The login_required decorator to protect views
from django.contrib.auth.decorators import login_required
# For class-based views[CBV]
from django.contrib.auth.mixins import LoginRequiredMixin
# For class-based views[CBV]
from django.views import View
# Import the User class (model)
from django.contrib.auth.models import User
# Import the RegisterForm from forms.py
from .forms import RegisterForm

def register_view(request):
    if request.method == "POST": # if the user submits something
        form = RegisterForm(request.POST)  # creates an instance of the form (RegisterForm) and fills it with the data the user submitted
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = User.objects.create_user(username=username, password=password) # creates a new user in the database
            login(request, user) # it logs in automaticaly for the user
            return redirect('home') # take them or redirect them back to the "home" page
    else:
        form = RegisterForm() # django will automatically attach form errors
    return render(request, 'accounts/register.html', {'form':form}) # shows the login page again but this time includes an error message so the user knows login failed


def login_view(request):
    error_message = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password) # checks if they match, if yes, returns the user object
        if user is not None: # checks if the user was successfully authenticated
            login(request, user) # this logs the user in and they remain logged in on other pages also
            next_url = request.POST.get('next') or request.GET.get('next') or 'home' # determines where to redirect the user after a successful login
            return redirect(next_url) # this sends the user to the next page(either where they were going before login, or the homepage)
        else:
            error_message = "Invalid Credentials!"
    return render(request, 'accounts/login.html', {'error':error_message}) 


def logout_view(request):
    if request.method == "POST": # the user clicked a logout button in a form that sends data to the server
        logout(request) # removes the user's session data
        return redirect('login') # after logging out, the user is sent to the login page
    else:
        return redirect('home') 

# Home View
# Using the decorator
@login_required # to keep the user in the hompage if they are logged in
def home_view(request):
    return render(request, 'auth1_app/home.html')

# Protected View
class ProtectedView(LoginRequiredMixin, View): # "LoginRequiredMixin" ensures that only authenticated users can access the ProtectedView, 
                                               # if an unathenticated user tries to access the view, they are redirected to /login/
    login_url = '/login/'
    # 'next' -> to redirect URL
    redirect_field_name = 'redirect_to'

    def get(self, request):
        return render(request, 'registration/protected.html')
