from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import Student
from .forms import StudentForm

# Create your views here.

#home view
def home(request):
    return render(request, 'home.html')

#login
def user_login(request):
    form = AuthenticationForm(request, data = request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    return render(request,'login.html',{'form': form})

#logout
def user_logout(request):
    logout(request)
    return redirect('login')

#signup
def user_signup(request):
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    return render(request, 'signup.html', {'form':form})

#create
def create_student(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    return render(request, 'create.html',{'form': form})

#Dislay
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students.html',{'students':students})

#updte
def update_student(request, id):
    student = get_object_or_404(Student, id = id)
    form = StudentForm(instance = student)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance = student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    return render(request,'update.html',{'form': form})

#Delete
def delete_student(request, id):
    student = get_object_or_404(Student, id = id)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request,'delete.html',{'student': student})


            

