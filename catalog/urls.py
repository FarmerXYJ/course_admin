from django.urls import path
from . import views

app_name = 'catalog'
urlpatterns = [
    path('', views.home, name='index'),
    path('about/', views.about),
    path('hello/', views.hello),
    path('courses/',views.CourseListView.as_view(),name='course_list'),
    path('courses/<int:id>',views.CourseDetailView.as_view(),name='course_detail'),
]