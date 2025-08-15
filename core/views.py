from django.shortcuts import render

def control(request):
    return render(request, "core/control.html")

def display(request):
    return render(request, "core/display.html")