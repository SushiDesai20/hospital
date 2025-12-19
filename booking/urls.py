from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('doctors/', views.doctors, name='doctors'),
    path('book/', views.book, name='book'),
    path('appointments/', views.appointments, name='appointments'),
]