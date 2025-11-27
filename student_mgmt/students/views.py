from django.shortcuts import render,redirect
from .models import Student
def add_student(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email = request.POST.get('email')
        course = request.POST.get('course')

        Student.objects.create(
            name=name,
            email=email,
            course=course
        )
        return redirect("add-student")
    return render(request,"add_student.html")

def list_student(request):
    students=Student.objects.all()
    return render(request,"list_students.html",{"students":students})

def edit_student(request,id):
    student=Student.objects.get(id=id)
    if request.method=="POST":
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.course= request.POST.get('course')
        student.save()
        return redirect('list-students')
    return render(request,'edit_student.html',{"student": student})

def delete_student(request,id):
    student=Student.objects.get(id=id)
    student.delete()
    return redirect('list-students')

def home(request):
    return render(request,"home.html")


