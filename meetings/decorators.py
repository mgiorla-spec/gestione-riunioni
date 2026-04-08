# meetings/decorators.py

from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import redirect

def moderator_required(function):
    # Questa funzione controlla se l'utente appartiene al gruppo 'Moderatori'
    actual_decorator = user_passes_test(
        lambda u: u.groups.filter(name='Moderatori').exists(),
        login_url='home' # Se il test fallisce, reindirizza alla home
    )
    return actual_decorator(function)