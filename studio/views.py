from django import get_version
from django.shortcuts import render
from django.http import HttpResponse

from .fake import COURSES

# Create your views here.

def index(request):
    total = sum(c['student_count'] for c in COURSES)
    return render(request, 'studio/index.html',
        {"courses":COURSES, 'total_students':total})

def courses_list(request):
    return render(request, 'studio/courses.html',
        {'courses':COURSES})

def courses_detail(request, id):
    course = next(c for c in COURSES if c['id'] == id)
    return render(request, 'studio/detail.html',
        {'course':course})

def about(request):
    # about.html 里只写了 {{ num }}，这里传 Django 版本号，页面上就是 version=6.1.4
    return render(request, 'studio/about.html',
        {'num': get_version()})
