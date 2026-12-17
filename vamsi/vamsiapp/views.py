from django.shortcuts import render

from django.http import HttpResponse


def home_view(request):

    message = "Welcome Home"
    return HttpResponse(message)

def about_view(request):

    return render(request,'about.html')


def employee_view(request):

    return render(request,'employee.html',{"ename":"vamsi","Id":1,"city":"Hyderabad"})

def student_view(request):

    data = {
        "name":"Ballu",
        "age":22,
        "city":"London",
        "height":5.3,
    }
    return render(request,'student.html',context=data)