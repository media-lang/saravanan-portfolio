from django.db import models
from django.conf import settings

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
