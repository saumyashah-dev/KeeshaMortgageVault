from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),

    # Public Website
    path('', include('apps.public_site.urls')),

    # Customer Accounts
    path('accounts/', include('apps.accounts.urls')),

    # Mortgage Options and Calculator
    path('mortgages/', include('apps.mortgages.urls')),

    # Consultations
    path('consultations/', include('apps.consultations.urls')),

    # Document Management
    path('documents/', include('apps.documents.urls')),

    # Enquiries
    path('enquiries/', include('apps.enquiries.urls')),

    # Admin Dashboard
    path('dashboard/', include('apps.dashboard.urls')),
]

# Development Media File Serving
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )