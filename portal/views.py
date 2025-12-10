from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Document, ClientProfile
from .forms import DocumentForm

@login_required
def dashboard(request):
    documents = Document.objects.filter(user=request.user)
    try:
        profile = ClientProfile.objects.get(user=request.user)
    except ClientProfile.DoesNotExist:
        profile = None
        
    context = {
        'documents': documents,
        'profile': profile
    }
    return render(request, 'portal/dashboard.html', context)

@login_required
def upload_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.user = request.user
            doc.save()
            return redirect('portal:dashboard')
    else:
        form = DocumentForm()
    
    return render(request, 'portal/upload.html', {'form': form})
