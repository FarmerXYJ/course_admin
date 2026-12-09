from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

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