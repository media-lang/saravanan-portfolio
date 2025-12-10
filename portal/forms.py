from django import forms
from .models import Document

class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['title', 'file']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input', 
                'placeholder': 'e.g. 2024 Tax Return',
                'style': 'width: 100%; padding: 1rem; background: rgba(2, 12, 27, 0.6); border: 1px solid rgba(255, 255, 255, 0.1); color: white; border-radius: 6px;'
            }),
            'file': forms.FileInput(attrs={
                'class': 'form-input',
                'style': 'width: 100%; padding: 1rem; background: rgba(2, 12, 27, 0.6); border: 1px solid rgba(255, 255, 255, 0.1); color: white; border-radius: 6px;'
            })
        }
