from django.shortcuts import render
from FacultyView.models import Student, Attendance
from django.http import HttpResponseRedirect
from django.urls import reverse
from datetime import date

# Create your views here.

def add_manually_post(request):
    if request.method == "POST":
        student_rolls = request.POST.getlist("student-name")
        for roll in student_rolls:
            try:
                student = Student.objects.get(s_roll=roll)
                Attendance.objects.get_or_create(student=student, date=date.today())
            except Student.DoesNotExist:
                pass
    return HttpResponseRedirect("/")


def submitted(request):
    return render(request, "StudentView/Submitted.html")
