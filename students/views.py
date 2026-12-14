
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Display students and add a new student
def home(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")

        Student.objects.create(name=name, email=email)
        return redirect("home")

    students = Student.objects.all()
    return render(request, "students/home.html", {"students": students})


# Update student details
def update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.email = request.POST.get("email")
        student.save()
        return redirect("home")

    return render(request, "students/update.html", {"student": student})


# Delete a student
def delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()

    return redirect("home")
