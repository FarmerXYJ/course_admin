from django.shortcuts import render
from django.http import HttpResponse,Http404,JsonResponse
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt

from .fake import COURSES

# Create your views here.

# JsonResponse 的输出参数：中文不转义成 \uXXXX
CN = {'ensure_ascii': False}

def hello(request):
    return HttpResponse('你好，这是Django课程平台')

def about(request):
    return HttpResponse('你好，本课程平台提供了选课、下订单等服务')

def home(request):
    agent=request.headers.get('User-Agent')
    if 'Mobile' in agent:
        return HttpResponse('你在用手机访问')
    else:
        return HttpResponse('你在用电脑访问')

@method_decorator(csrf_exempt,name='dispatch')
class CourseListView(View):
    def get(self,request):
        rows=COURSES
        keyword=request.GET.get('keyword')
        if keyword:
            rows=[c for c in rows if keyword in c['title']]
        level = request.GET.get('level')
        if level:
            rows=[c for c in rows if c['level']==int(level)]
        return JsonResponse(rows,safe=False,json_dumps_params=CN)

def find_course(id):
    for c in COURSES:
        if c['id']==id:
            return c
    raise Http404('课程不存在')

@method_decorator(csrf_exempt,name='dispatch')
class CourseDetailView(View):
    def get(self,request,id):
        return JsonResponse(find_course(id),json_dumps_params=CN)


    def delete(self,request,id):
        for c in COURSES:
            if c['id']==id:
                COURSES.remove(c)
                return HttpResponse('删除成功')
        raise Http404('课程不存在')
        
        





