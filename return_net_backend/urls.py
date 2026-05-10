from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # This MUST be here for the dashboard
    path('api/', include('api.urls')), # This points to your Matching Logic
]