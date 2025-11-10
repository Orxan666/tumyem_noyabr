from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from os import getenv

urlpatterns = [
    path(getenv('ADMIN_URL', 'admin/'), admin.site.urls),  # Admin panel URL-i
    path('', include('core.urls')),  # Core tətbiqi üçün baza URL
    path('', include('contact.urls')),  # Contact tətbiqi üçün baza URL
    path('i18n/', include('django.conf.urls.i18n')),  # Dil dəstəyi
]


# Media faylları üçün əlavə olunur (yalnız DEBUG rejimində)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

