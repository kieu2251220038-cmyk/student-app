from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Student
from .forms import StudentForm
import json

# Trang chủ
def home(request):
    students = Student.objects.all().order_by('-id')
    return render(request, 'students/home.html', {'students': students})

# Trang thêm sinh viên
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm()
    return render(request, 'students/add_student.html', {'form': form})

# Trang about
def about(request):
    return render(request, 'students/about.html')

# Health Check
def health(request):
    return JsonResponse({"status": "ok"})

# API GET + POST
def student_api(request):
    if request.method == 'GET':
        students = list(Student.objects.values())
        return JsonResponse(students, safe=False)

    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            student = Student.objects.create(
                full_name=data.get('full_name'),
                student_code=data.get('student_code'),
                class_name=data.get('class_name'),
                email=data.get('email')
            )
            return JsonResponse({
                "message": "Student added successfully",
                "id": student.id
            }, status=201)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)