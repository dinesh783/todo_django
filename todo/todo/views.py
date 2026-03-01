from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.http import HttpResponse
from todo import models
from todo.models import TODOO
from django.contrib.auth import authenticate,login,logout


def signup(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        emailid = request.POST.get('emailid')
        pwd = request.POST.get('pwd')

        print(fnm, emailid, pwd)

        # Check if username already exists
        if User.objects.filter(username=fnm).exists():
            return HttpResponse("Username already exists. Try another.")

        # Create user
        my_user = User.objects.create_user(username=fnm, email=emailid, password=pwd)
        my_user.save()

        return redirect('loginn')

    return render(request, 'signup.html')

def loginn(request):
    if request.method=='POST':
        fnm=request.POST.get('fnm')
        pwd=request.POST.get('pwd')
        print(fnm,pwd)
        userr=authenticate(request,username=fnm,password=pwd)
        if userr is not None:
            login(request,userr)
            return redirect('todopage')
        else:
            return redirect('/loginn')
    return render(request,'loginn.html')


def todo(request):
    if not request.user.is_authenticated:
        return redirect('loginn')

    if request.method == 'POST':
        title = request.POST.get('title')
        models.TODOO.objects.create(title=title, user=request.user)

    res = models.TODOO.objects.filter(user=request.user).order_by('-date')
    return render(request, 'todo.html', {'res': res})

def signout(request):
    logout(request)
    return redirect('loginn')

def delete_todo(request, id):
    obj = TODOO.objects.get(srno=id)
    obj.delete()
    return redirect('todopage')


def edit_todo(request, id):
    obj = TODOO.objects.get(srno=id)
    if request.method == 'POST':
        obj.title = request.POST.get('title')
        obj.save()
        return redirect('todopage')
    return render(request, 'edit_todo.html', {'obj': obj})