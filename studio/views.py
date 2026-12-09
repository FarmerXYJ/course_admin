from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def index(request):
    return render(request, 'studio/index.html',{"teacher_name":'李老师'})

def courses(request):
    return HttpResponse('我的课程')

def about(request):
    return render(request, 'studio/about.html',{"num":'0.1'})