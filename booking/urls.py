from django.urls import path
from . import views

urlpatterns = [
    path('doctor-logout/', views.doctor_logout, name='doctor_logout'),
path('patient-logout/', views.patient_logout, name='patient_logout'),
]