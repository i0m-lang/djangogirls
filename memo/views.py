from django.shortcuts import render

def home(request):
    return render(request, "memo/home.html")