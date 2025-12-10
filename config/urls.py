from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('portal/', include('portal.urls')),
    # Auth URLs
    path('accounts/', include('django.contrib.auth.urls')),
]
