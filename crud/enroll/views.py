from django.shortcuts import redirect, render
from .forms import StudentRegistration
from .models import *

# Create your views here.

def home(request):
    return render(request, 'enroll/home.html')


def show(request):
    student = User.objects.all()
    return render(request,'enroll/show.html',{'student':student})


def add(request):
    if request.method == 'POST':
        form = StudentRegistration(request.POST)
        if form.is_valid():
            form.save()
            return redirect('show') 
    else:
        form = StudentRegistration()
        return render(request,'enroll/add.html' ,{'form':form})


def update(request, userid):
    user = User.objects.get(id = userid)
    if request.method == 'POST':  
        form = StudentRegistration(request.POST, instance=user)
        if form.is_valid():
            form.save()
        return redirect('show')
    else:
        form = StudentRegistration(instance=user)
    return render(request,'enroll/update.html',{'form':form})


def delete (request, userid):
    user = User.objects.get(id = userid)
    user.delete()
    return redirect('show')
