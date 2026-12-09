from django.urls import path
from . import views

app_name = 'studio'
urlpatterns = [
    path('', views.index, name='index'),
    path('courses/', views.courses),
    path('about/', views.about),
]