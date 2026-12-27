from django.shortcuts import render , redirect
from django.views import View
from django.contrib.auth import login, logout , authenticate
from django.contrib.auth.models import User
from django.contrib import messages


from .forms import RegisterForm , LoginForm
from .models import DeveloperProfile, Skill,UserProfile
from portfolio.models import Portfolio
from ticket.models import Ticket

class RegisterView(View):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('panel')
        return super().dispatch(request, *args, **kwargs)
    def get(self, request):
        return render(request, 'register.html')
    def post(self, request):
        form = RegisterForm(request.POST)
        if form.is_valid():
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            phone = form.cleaned_data['phone']
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password1 = form.cleaned_data['password1']
            password2 = form.cleaned_data['password2']
            if password1 != password2:
                messages.error(request,'passwords do not match')
                return redirect('register')
            if User.objects.filter(username=username).exists():
                messages.error(request,'username already exists')
                return redirect('register')
            if UserProfile.objects.filter(phone_number=phone).exists():
                messages.error(request,'this phone already exists')
                return redirect('register')

            user = User.objects.create_user(username=username, email=email,first_name=first_name, last_name=last_name, password=password1)
            UserProfile.objects.create(user=user, phone_number=phone,email=email)

            login(request, user)
            messages.success(request, 'you are now registered')
            return redirect('panel')
        messages.error(request, 'invalid form data')
        return redirect('register')

class LoginView(View):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('panel')
        return super().dispatch(request, *args, **kwargs)
    
    def get(self, request):
        return render(request, 'login.html')
    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is None:
                messages.error(request, 'invalid credentials')
                return redirect('login')
            login(request, user)
            messages.success(request, 'you are now logged in')
            return redirect('panel')
        messages.error(request, 'invalid form data')
        return redirect('login')







class PanelView(View):
    def get(self,request):
        if not request.user.is_authenticated:
            return redirect('login')
        tickets = Ticket.objects.filter(by_user=request.user).all()
        userprofile, _ = UserProfile.objects.get_or_create(user=request.user)
        return render(request,'panel.html',{'ticket':tickets,'profile':userprofile})










class LogoutView(View):
    def post(self,request):
        if not request.user.is_authenticated:
            return redirect('home')
        logout(request)
        return redirect('home')





class DeveloperView(View):
    def get(self,request):
        if not request.user.is_authenticated or not request.user.is_staff:
            return redirect('login')
        skills = Skill.objects.all()
        projects = Portfolio.objects.all()
        developer = DeveloperProfile.objects.all()
        dev = DeveloperProfile.objects.filter(user=request.user).first()
        chats = Ticket.objects.select_related('by_user').order_by('-id')

        return render(request,'developer.html',{'user':request.user,'skills':skills,'projects':projects, 'developer':developer,'dev':dev,'chats':chats})
    










