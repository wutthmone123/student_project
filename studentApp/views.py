from django.shortcuts import render, redirect, get_object_or_404
from .models import studentApp
from .forms import StudentForm

def student_list(request):
    students = studentApp.objects.all()   # Query all students
    return render(request, 'studentApp/student_list.html', {'students': students})

def create_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'studentApp/create_student.html', {'form': form})

def update_student(request, pk):
    student = get_object_or_404(studentApp, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'studentApp/create_student.html', {'form': form})

def delete_student(request, pk):
    student = get_object_or_404(studentApp, pk=pk)
    student.delete()
    return redirect('student_list')

