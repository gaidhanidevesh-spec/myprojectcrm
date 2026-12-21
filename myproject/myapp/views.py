from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Teacher, collage
from .forms import StudentForm, TeacherForm, CollageForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
"""
def home(request):
    con = {'name': "anjali"}
    return render(request, "index.html", con)
"""

def Home(request):
    return render(request, "index.html")


def About(request):
    return render(request, "about.html")


def Contact(request):
    return render(request, "contact.html")


def Student_page(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("homepage")
    else:
        form = StudentForm()

    return render(request, "student.html", {"form": form})


# fetch all data
def s_adminpage(request):
    student = Student.objects.all()
    return render(request, "studadmin.html", {"student": student})


# updateinfostudent
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("homepage")
    else:
        form = StudentForm(instance=student)

    return render(request, "update.html", {"form": form})


# Delete student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect("s_adminpage")

#post data
def Teacher_page(request):
    if request.method == "POST":
        form = TeacherForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("homepage")
    else:
        form = TeacherForm()

    return render(request, "Teacher.html", {"form": form})


#fetchall
def t_adminpage(request):
    teacher = Teacher.objects.all()
    return render(request, "teacheradmin.html", {"teacher": teacher})


# Delete student
def delete_teacher(request, id):
    student = get_object_or_404(Teacher, id=id)
    student.delete()
    return redirect("t_adminpage")

#updateteacherprofile

def update_teacher(request, id):
    student = get_object_or_404(Teacher, id=id)

    if request.method == "POST":
        form = TeacherForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("homepage")
    else:
        form = TeacherForm(instance=student)

    return render(request, "update_teacher.html", {"form": form})


def Collage_page(request):
    form = CollageForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("homepage")
    else:
        form = CollageForm()

    return render(request, "collage.html", {"form": form})

#fetch collage data 
def C_adminpage(request):
    info = collage.objects.all()
    return render(request, "collageadmin.html", {"collage": info})

#delete collage data
def delete_collage(request, id):
    collage1 = get_object_or_404(collage, id=id)
    collage1.delete()
    return redirect("cadmin")

#update data
# updateinfostudent
def update_collage(request, id):
    c_stud = get_object_or_404(collage, id=id)

    if request.method == "POST":
        form = CollageForm(request.POST, instance=c_stud)
        if form.is_valid():
            form.save()
            return redirect("homepage")
    else:
        form = CollageForm(instance=c_stud)

    return render(request, "c_updatedata.html", {"form": form})


def user_login(request):
  
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid Username or Password")

    return render(request, "login.html")


@login_required(login_url='login')
def dashboard(request):
    return render(request, "dashboard.html")


def user_logout(request):
    logout(request)
    return redirect("login")

