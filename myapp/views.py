from django.shortcuts import redirect, render
from django.contrib.auth.forms import AuthenticationForm
from .forms import Registerform
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from .models import Contact

# Create your views here.
def index(request):
    return render(request, 'index.html')
def contact(request):
        if request.method=="POST":
            name =request.POST.get("name")
            email =request.POST.get("email")
            message =request.POST.get("message")

            Contact.objects.create(name=name,email=email,message=message)
            return render(request, 'contact.html')
        return render(request, 'contact.html')
def shop(request):
    return render(request, 'shop.html')
def testimonial(request):
    return render(request, 'testimonial.html')
def register(request):
    if request.method=='POST':
            form=Registerform(request.POST)
            if form.is_valid():
               form.save()#save user to db
               return redirect('index')
    else:
        form=Registerform()
    return render(request, 'register.html',{'form':form})

def User_login(request):
    if request.method=='POST':
        form=AuthenticationForm(data=request.POST)
        if form.is_valid():
             user=form.get_user()
             login(request,user)
             return redirect('profile')
    else:
          form=AuthenticationForm()
    return render(request, 'login.html',{'form':form})
@login_required
def profile(request):
    return render(request, 'profile.html')
def logout_user(request):
     logout(request)
     return redirect('index')
