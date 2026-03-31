from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_student, name='add_student'),
    path('about/', views.about, name='about'),
    path('health/', views.health, name='health'),
    path('api/students/', views.student_api, name='student_api'),
]