import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

try:
    if User.objects.filter(username='admin').exists():
        u = User.objects.get(username='admin')
        u.set_password('admin123')
        u.save()
        print("Admin user found. Password reset to 'admin123'.")
    else:
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print("Admin user created with password 'admin123'.")
except Exception as e:
    print(f"Error: {e}")
