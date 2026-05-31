from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Include accounts app URLs with namespace to avoid name conflicts
    path('users/', include('accounts.urls', namespace='accounts')),

    # Redirect "/" to "/users/" (temporary redirect).
    path('', RedirectView.as_view(url='/users/', permanent=False)),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
