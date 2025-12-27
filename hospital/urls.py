from django.contrib import admin
from django.contrib import admin
from django.urls import path
from booking import views

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Home
    path('', views.home, name='home'),

    # Doctor URLs
    path('doctor-login/', views.doctor_login, name='doctor_login'),
    path('doctor-register/', views.doctor_register, name='doctor_register'),
    path('doctor-dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('doctor-logout/', views.doctor_logout, name='doctor_logout'),

    # Patient URLs
    path('patient-login/', views.patient_login, name='patient_login'),
    path('patient-signup/', views.patient_signup, name='patient_signup'),
    path('patient-dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('patient-logout/', views.patient_logout, name='patient_logout'),

    # Booking / Appointments
    path('book/', views.book, name='book'),
    path('appointments/', views.appointments, name='appointments'),
    path('doctors/', views.doctors, name='doctors'),
]