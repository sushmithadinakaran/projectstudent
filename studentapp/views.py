from django.shortcuts import render,redirect,get_object_or_404,HttpResponse
from .models import student
from .forms import studentform
from django.db.models import Q

# Create your views here.
def studentlist(request):
    students=student.objects.all()
    print(student)
    return render(request,"studentlist.html",{'student':students})

def updatelist(request,id):
    student1=student.objects.get(id=id)
    partdata=studentform(instance=student1)
    if request.method=="POST":
        partdata=studentform(request.POST,instance=student1)
        if partdata.is_valid():
            partdata.save()
            return redirect("/")


    return render(request,"update.html",{"form":partdata})

def delete(request,id):
    sush=get_object_or_404(student,id=id)
    if request.method=="POST":
        sush.delete()
        return redirect("/")

    return render(request,"delete.html",{"partdata1":sush})

def add(request):
    fm=studentform()
    if request.method=="POST":
        fm=studentform(request.POST)
        if fm.is_valid():
            fm.save()
            return redirect("/")
    return render(request,"add.html",{"form":fm})
def searchstudent(request):
    if request.method=="POST":
        search=request.POST.get("output")
        student1=student.objects.all()
        std=None
        if search:
            std=student1.filter(
                Q(fname__icontains=search)|
                 Q(lname__icontains=search)|
                  Q(email__icontains=search)|
                   Q(branch__icontains=search))
        return render(request,"studentlist.html",{'student':std})
    return HttpResponse("an error occured")
