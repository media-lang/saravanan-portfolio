from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Service, Testimonial, ContactMessage

def home(request):
    services_preview = Service.objects.all()[:3]
    return render(request, 'home.html', {'services': services_preview})

def about(request):
    return render(request, 'about.html')

def services(request):
    all_services = Service.objects.all()
    return render(request, 'services.html', {'services': all_services})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        service = request.POST.get('service')
        message = request.POST.get('message')
        
        ContactMessage.objects.create(
            name=name,
            email=email,
            service_needed=service,
            message=message
        )
        return redirect('contact')
        
    return render(request, 'contact.html')
