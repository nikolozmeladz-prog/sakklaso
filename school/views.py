from django.shortcuts import render, redirect, get_object_or_404
from .models import Classroom, Student


def student_list(request):
    students = Student.objects.all()
    classrooms = Classroom.objects.all()

    return render(request, "school/student_list.html", {
        "students": students,
        "classrooms": classrooms
    })


def create_classroom(request):
    if request.method == "POST":
        name = request.POST.get("name")
        level = request.POST.get("level")

        Classroom.objects.create(
            name=name,
            level=level
        )

        return redirect("student_list")

    return render(request, "school/create_classroom.html")


def create_student(request):
    classrooms = Classroom.objects.all()

    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        age = request.POST.get("age")
        classroom_id = request.POST.get("classroom")

        Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            age=age if age else None,
            classroom_id=classroom_id
        )

        return redirect("student_list")

    return render(request, "school/create_student.html", {
        "classrooms": classrooms
    })


def classroom_students(request, id):
    classroom = get_object_or_404(Classroom, id=id)

    students = Student.objects.filter(
        classroom=classroom
    )

    return render(request, "school/classroom_students.html", {
        "classroom": classroom,
        "students": students
    })


def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    classrooms = Classroom.objects.all()

    if request.method == "POST":
        student.first_name = request.POST.get("first_name")
        student.last_name = request.POST.get("last_name")

        age = request.POST.get("age")
        student.age = age if age else None

        student.classroom_id = request.POST.get("classroom")

        student.save()

        return redirect("student_list")

    return render(request, "school/update_student.html", {
        "student": student,
        "classrooms": classrooms
    })


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()

    return redirect("student_list")


def delete_classroom(request, id):
    classroom = get_object_or_404(Classroom, id=id)

    if request.method == "POST":
        classroom.delete()

    return redirect("student_list")
