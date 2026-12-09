from django.urls import path
from . import views

app_name = 'catalog'
urlpatterns = [
    path('', views.home, name='index'),
    path('about/', views.about),
    path('hello/', views.hello),

]