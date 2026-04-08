from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('register/', views.sign_up_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='meetings/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # LA ROTTA DEVE ESSERE QUI
    path('archivio/', views.archivio_view, name='archivio'),
    
    path('argomento/nuovo/', views.crea_argomento_view, name='crea_argomento'),
    path('argomento/<int:pk>/modifica/', views.modifica_argomento_view, name='modifica_argomento'),
    path('riunione/<str:date_string>/', views.riunione_view, name='vista_riunione'),
    path('riunione/<str:date_string>/archivia/', views.archivia_riunione_view, name='archivia_riunione'),
    path('argomento/<int:pk>/aggiorna-stato/<str:nuovo_stato>/', views.aggiorna_stato_argomento_view, name='aggiorna_stato_argomento'),
    path('argomento/<int:argomento_pk>/aggiungi-attivita/', views.aggiungi_attivita_view, name='aggiungi_attivita'),
    path('attivita/<int:pk>/aggiorna-stato/', views.aggiorna_stato_attivita_view, name='aggiorna_stato_attivita'),
    path('attivita/<int:pk>/modifica/', views.modifica_attivita_view, name='modifica_attivita'),
]