from django.shortcuts import render
from .models import Doctor, Appointment

def home(request):
    return render(request, 'booking/home.html')

def doctors(request):
    doctors = Doctor.objects.all()
    return render(request, 'booking/doctors.html', {'doctors': doctors})

def book(request):
    doctors = Doctor.objects.all()
    if request.method == "POST":
        name = request.POST['name']
        doctor_id = request.POST['doctor']
        date = request.POST['date']
        time = request.POST['time']
        Appointment.objects.create(
            patient_name=name,
            doctor_id=doctor_id,
            date=date,
            time=time,
            status="Pending"
        )
        return render(request, 'booking/confirmation.html', {'name': name})
    return render(request, 'booking/book.html', {'doctors': doctors})

def appointments(request):
    appointments = Appointment.objects.all()
    return render(request, 'booking/appointments.html', {'appointments': appointments})