from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor, Appointment, Patient

# Home
def home(request):
    return render(request, 'booking/home.html')

# List of doctors
def doctors(request):
    docs = Doctor.objects.all()
    return render(request, 'booking/doctors.html', {'doctors': docs})

# Book appointment
def book(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        doctor_id = request.POST.get('doctor')
        date = request.POST.get('date')
        time = request.POST.get('time')

        username = name.replace(' ', '').lower()
        patient, created = Patient.objects.get_or_create(
            username=username,
            defaults={'name': name, 'password': ''}
        )

        doctor = get_object_or_404(Doctor, id=doctor_id)
        Appointment.objects.create(patient=patient, doctor=doctor, date=date, time=time)
        return render(request, 'booking/confirmation.html', {'name': name})

    docs = Doctor.objects.all()
    return render(request, 'booking/book.html', {'doctors': docs})

# View all appointments
def appointments(request):
    appts = Appointment.objects.select_related('patient', 'doctor').all()
    data = []
    for a in appts:
        data.append({
            'patient_name': a.patient.name,
            'doctor': a.doctor,
            'date': a.date,
            'time': a.time,
            'status': a.status
        })
    return render(request, 'booking/appointments.html', {'appointments': data})

# Doctor auth
def doctor_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            doctor = Doctor.objects.get(username=username, password=password)
            request.session['doctor_id'] = doctor.id
            return redirect('doctor_dashboard')
        except Doctor.DoesNotExist:
            return render(request, 'booking/doctor_login.html', {'error': 'Invalid credentials'})
    return render(request, 'booking/doctor_login.html')

def doctor_register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        specialization = request.POST.get('specialization')
        username = request.POST.get('username')
        password = request.POST.get('password')
        Doctor.objects.create(name=name, specialization=specialization, username=username, password=password)
        return render(request, 'booking/doctor_register.html', {'success': True})
    return render(request, 'booking/doctor_register.html')

def doctor_logout(request):
    request.session.pop('doctor_id', None)
    return redirect('home')

# Patient auth
def patient_signup(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        username = request.POST.get('username')
        password = request.POST.get('password')
        Patient.objects.create(name=name, username=username, password=password)
        return redirect('patient_login')
    return render(request, 'booking/patient_signup.html')

def patient_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            patient = Patient.objects.get(username=username, password=password)
            request.session['patient_id'] = patient.id
            return redirect('patient_dashboard')
        except Patient.DoesNotExist:
            return render(request, 'booking/patient_login.html', {'error': 'Invalid credentials'})
    return render(request, 'booking/patient_login.html')

def patient_dashboard(request):
    patient_id = request.session.get('patient_id')
    if not patient_id:
        return redirect('patient_login')
    patient = get_object_or_404(Patient, id=patient_id)
    appts = Appointment.objects.filter(patient=patient)
    return render(request, 'booking/patient_dashboard.html', {'patient': patient, 'appointments': appts})

def patient_logout(request):
    request.session.pop('patient_id', None)
    return redirect('home')

# Doctor dashboard (existing)
def doctor_dashboard(request):
    # Ensure doctor is logged in
    doctor_id = request.session.get('doctor_id')
    if not doctor_id:
        return redirect('doctor_login')

    doctor = get_object_or_404(Doctor, id=doctor_id)

    # Handle Accept/Reject actions
    if request.method == "POST":
        appt_id = request.POST.get('appt_id')
        action = request.POST.get('action')
        appt = get_object_or_404(Appointment, id=appt_id, doctor=doctor)
        appt.status = "Accepted" if action == "accept" else "Rejected"
        appt.save()

    # Fetch appointments for this doctor
    appointments = Appointment.objects.filter(doctor=doctor)
    return render(request, 'booking/doctor_dashboard.html', {
        'doctor': doctor,
        'appointments': appointments
    })