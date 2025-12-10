from django.db import models
from django.conf import settings
import os

def user_directory_path(instance, filename):
    # file will be uploaded to MEDIA_ROOT/user_<id>/<filename>
    return 'user_{0}/{1}'.format(instance.user.id, filename)

class Document(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to=user_directory_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def filename(self):
        return os.path.basename(self.file.name)

    def __str__(self):
        return f"{self.title} ({self.user.username})"

class ClientProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    tax_status = models.CharField(
        max_length=50, 
        choices=[('Pending', 'Pending'), ('In Progress', 'In Progress'), ('Filed', 'Filed')],
        default='Pending'
    )
    last_filing_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Profile: {self.user.username}"
