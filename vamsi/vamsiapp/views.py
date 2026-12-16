from django.shortcuts import render

from django.http import HttpResponse


def home_view(request):

    message = "Welcome Home"
    return HttpResponse(message)
