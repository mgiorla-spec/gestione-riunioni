# meetings/forms.py

from django import forms
from .models import Argomento

class ArgomentoForm(forms.ModelForm):
    class Meta:
        model = Argomento
        # Specifichiamo quali campi del modello mostrare nel form
        fields = [
            'data_riunione',
            'descrizione',
            'importanza',
            'domanda_specifica',
            'classificazione',
        ]
        # Possiamo anche aggiungere dei widget per migliorare l'interfaccia
        widgets = {
            'data_riunione': forms.DateInput(attrs={'type': 'date'}),
        }
# meetings/forms.py
# ... (le altre importazioni e la classe ArgomentoForm) ...
from .models import Attivita

class AttivitaForm(forms.ModelForm):
    class Meta:
        model = Attivita
        # Specifichiamo i campi che l'utente dovrà compilare
        fields = ['descrizione', 'responsabile', 'data_inizio', 'data_fine']
        # Aggiungiamo i widget per i campi data
        widgets = {
            'data_inizio': forms.DateInput(attrs={'type': 'date'}),
            'data_fine': forms.DateInput(attrs={'type': 'date'}),
        }