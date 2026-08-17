from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import *
import uuid
from django.core.mail import send_mail
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from django.core.mail import EmailMessage, send_mail
from django.conf import settings
from django.template.loader import render_to_string


# Create your views here.
def home(request):
    return render(request, 'home.html')

def login(request):
    return render(request, 'login.html')

def register(request):
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            if User.objects.filter(username=username).first():
                messages.success(request, 'Username is taken')
                return redirect('register')
            
            if User.objects.filter(email=email).first():
                messages.success(request, 'Email')
                return redirect('register')
            
            user_obj = User.objects.create(username=username, email=email)
            user_obj.set_password(password)
            user_obj.save()
            
            auth_token = str(uuid.uuid4())
            
            profile_obj = Profile.objects.create(user=user_obj, auth_token=auth_token)
            profile_obj.save()
            send_email(email, auth_token)
            return redirect('token')
            
            
        except:
            pass

    
    return render(request, 'register.html')

def success(request):
    return render(request, 'success.html')

def token(request):
    return render(request, 'token.html')

def send_email(email, token):
    subject = 'Your account needs to be verified',
    message = f'Hi paste the link to verify your account http://127.0.0.1:8000/verify/{token}'
    email_from = settings.EMAIL_HOST_USER
    recipient_list = [email]
    send_mail(subject, message, email_from, recipient_list)