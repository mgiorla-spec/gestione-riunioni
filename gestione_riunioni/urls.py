# gestione_riunioni/urls.py

from django.contrib import admin
from django.urls import path, include # Assicurati che 'include' sia importato

urlpatterns = [
    path('admin/', admin.site.urls),
    # Includiamo tutti gli URL dal file meetings/urls.py
    path('', include('meetings.urls')),
]