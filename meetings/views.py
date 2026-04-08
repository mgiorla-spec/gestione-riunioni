from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import Group
from django.views.generic import TemplateView
from django.utils import timezone
from collections import OrderedDict
from django.db.models import Count  # Assicurati che questa importazione ci sia

from .models import Argomento, Attivita
from .forms import ArgomentoForm, AttivitaForm
from .decorators import moderator_required


# --- Viste di Autenticazione e Dashboard ---

def sign_up_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            try:
                gruppo_partecipanti = Group.objects.get(name='Partecipanti')
                user.groups.add(gruppo_partecipanti)
            except Group.DoesNotExist:
                pass
            login(request, user)
            return redirect('home')
        else:
            print("ERRORI DI VALIDAZIONE:", form.errors.as_json())
    else:
        form = UserCreationForm()
    return render(request, 'meetings/register.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'meetings/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['prossimi_argomenti'] = Argomento.objects.filter(
            creato_da=self.request.user,
            archiviato=False
        ).order_by('data_riunione')
        return context

# --- Viste per la Gestione della Riunione ---

@login_required
@moderator_required
def riunione_view(request, date_string):
    view_date = timezone.datetime.strptime(date_string, '%Y-%m-%d').date()
    argomenti_del_giorno = Argomento.objects.filter(data_riunione=view_date)
    argomenti_raggruppati = OrderedDict()
    
    for classificazione_tuple in Argomento.CLASSIFICAZIONI:
        classificazione = classificazione_tuple[0]
        argomenti_per_classificazione = argomenti_del_giorno.filter(classificazione=classificazione)
        if argomenti_per_classificazione.exists():
            argomenti_raggruppati[classificazione] = argomenti_per_classificazione

    is_moderator = request.user.groups.filter(name='Moderatori').exists()

    context = {
        'data_riunione': view_date,
        'argomenti_raggruppati': argomenti_raggruppati,
        'is_moderator': is_moderator,
    }
    
    return render(request, 'meetings/riunione.html', context)


@login_required
@moderator_required
def archivia_riunione_view(request, date_string):
    view_date = timezone.datetime.strptime(date_string, '%Y-%m-%d').date()
    Argomento.objects.filter(data_riunione=view_date).update(archiviato=True)
    return redirect('home')


# LA FUNZIONE PER LA PAGINA DI ARCHIVIO DEVE ESSERE QUI
@login_required
def archivio_view(request):
    riunioni_archiviate = Argomento.objects.filter(
        archiviato=True
    ).values('data_riunione').annotate(
        num_argomenti=Count('id')
    ).order_by('-data_riunione')

    context = {
        'riunioni_archiviate': riunioni_archiviate
    }
    return render(request, 'meetings/archivio.html', context)


# --- Viste per Argomenti e Attività ---

@login_required
def crea_argomento_view(request):
    if request.method == 'POST':
        form = ArgomentoForm(request.POST)
        if form.is_valid():
            argomento = form.save(commit=False)
            argomento.creato_da = request.user
            argomento.save()
            return redirect('home')
    else:
        form = ArgomentoForm()
    return render(request, 'meetings/crea_argomento.html', {'form': form})


@login_required
def modifica_argomento_view(request, pk):
    argomento = get_object_or_404(Argomento, pk=pk)
    if argomento.creato_da != request.user:
        return redirect('home') 
    if argomento.archiviato:
        return redirect('home')
    if request.method == 'POST':
        form = ArgomentoForm(request.POST, instance=argomento)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ArgomentoForm(instance=argomento)
    context = {'form': form, 'argomento': argomento}
    return render(request, 'meetings/modifica_argomento.html', context)


@login_required
@moderator_required
def aggiorna_stato_argomento_view(request, pk, nuovo_stato):
    argomento = get_object_or_404(Argomento, pk=pk)
    stati_validi = [stato[0] for stato in Argomento.STATI_RIUNIONE]
    if nuovo_stato in stati_validi:
        argomento.stato_in_riunione = nuovo_stato
        argomento.save()
    data_stringa = argomento.data_riunione.strftime('%Y-%m-%d')
    return redirect('vista_riunione', date_string=data_stringa)


@login_required
@moderator_required
def aggiungi_attivita_view(request, argomento_pk):
    argomento = get_object_or_404(Argomento, pk=argomento_pk)
    if request.method == 'POST':
        form = AttivitaForm(request.POST)
        if form.is_valid():
            attivita = form.save(commit=False)
            attivita.argomento = argomento
            attivita.save()
            data_stringa = argomento.data_riunione.strftime('%Y-%m-%d')
            return redirect('vista_riunione', date_string=data_stringa)
    else:
        form = AttivitaForm()
    context = {'form': form, 'argomento': argomento}
    return render(request, 'meetings/aggiungi_attivita.html', context)


@login_required
def modifica_attivita_view(request, pk):
    attivita = get_object_or_404(Attivita, pk=pk)
    is_moderator = request.user.groups.filter(name='Moderatori').exists()
    if attivita.responsabile != request.user and not is_moderator:
        return redirect('home')
    if request.method == 'POST':
        form = AttivitaForm(request.POST, instance=attivita)
        if form.is_valid():
            form.save()
            data_stringa = attivita.argomento.data_riunione.strftime('%Y-%m-%d')
            return redirect('vista_riunione', date_string=data_stringa)
    else:
        form = AttivitaForm(instance=attivita)
    context = {'form': form, 'attivita': attivita}
    return render(request, 'meetings/modifica_attivita.html', context)


@login_required
@moderator_required
def aggiorna_stato_attivita_view(request, pk):
    attivita = get_object_or_404(Attivita, pk=pk)
    if request.method == 'POST':
        nuovo_stato = request.POST.get('stato_avanzamento')
        stati_validi = [stato[0] for stato in Attivita.STATI_AVANZAMENTO]
        if nuovo_stato in stati_validi:
            attivita.stato_avanzamento = nuovo_stato
            attivita.save()
    data_stringa = attivita.argomento.data_riunione.strftime('%Y-%m-%d')
    return redirect('vista_riunione', date_string=data_stringa)