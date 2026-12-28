from django import get_version
from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse
from django.db.models import Q
from django.core.paginator import Paginator

from catalog.models import Teacher

from .fake import COURSES
from .forms import FeedbackForm,CourseSearchForm

# Create your views here.

def index(request):
    total = sum(c['student_count'] for c in COURSES)
    return render(request, 'studio/index.html',
        {"courses":COURSES, 'total_students':total,
        'teacher_count':Teacher.objects.count()})

def calc(request):
    try:
        a=request.GET.get('a')
        a=int(a)
        b=request.GET.get('b')
        b=int(b)
    except:
        return HttpResponse('参数不对')
    return HttpResponse(f'a={a},b={b},a+b={a+b}')
    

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

def teacher_list(request):
    name=request.GET.get('name','').strip()
    title=request.GET.get('title','')
    q=Q()
    if name:
        q &= Q(name__contains=name)
    if title:
        q &= Q(title=title)
    teachers = Teacher.objects.filter(q).order_by('-create_time')
    page_obj = Paginator(teachers, 5).get_page(request.GET.get('page'))
    return render(request, 'studio/teacher_list.html',{
        'page_obj':page_obj, 'name':name, 'title':title, 'titles':Teacher.Title.choices
    })


def teacher_detail(request,id):
    teacher=get_object_or_404(Teacher,pk=id)
    return render(request,'studio/teacher_detail.html',{'teacher':teacher})


def feedback(request):
    if request.method == 'POST':
        form=FeedbackForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            return HttpResponse('已收到反馈')
    else:
        form=FeedbackForm()    
    return render(request,'studio/feedback.html',{'form':form})

















