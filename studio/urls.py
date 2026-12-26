from django.urls import path
from . import views

app_name = 'studio'
urlpatterns = [
    path('', views.index, name='index'),
    path('calc/', views.calc, name='calc'),
    path('courses/', views.courses_list, name='course_list'),
    path('courses/<int:id>/', views.courses_detail, name='course_detail'),
    path('about/', views.about, name='about'),
    path('teacher/', views.teacher_list, name='teacher'),
    path('teacher/<int:id>/', views.teacher_detail, name='teacher_detail'),
    path('feedback/', views.feedback, name='feedback'),
]