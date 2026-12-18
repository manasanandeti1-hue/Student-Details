from django.http import request
from django.shortcuts import render,redirect

from app.models import student

# Create your views here.
def index(request):
    data=student.objects.all().order_by('id')
    return render(request,'app/index.html',{'data':data})


def insertdata(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        gender=request.POST.get('gender')

        from app.models import student
        s=student(name=name,email=email,age=age,gender=gender)
        s.save()
        return redirect("/")
    return render(request,'app/index.html')

def updateData(request,id):
    x=student.objects.get(id=id)
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        gender=request.POST.get('gender')
        x.name=name
        x.email=email
        x.age=age
        x.gender=gender
        x.save()
        return redirect('/')
    return render(request,'app/edit.html',{'x':x})

def deleteData(request, id):
    x = student.objects.get(id=id)
    x.delete()
    return redirect('/')

