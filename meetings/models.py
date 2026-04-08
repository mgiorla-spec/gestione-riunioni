from django.db import models
from django.contrib.auth.models import User

# Modello per rappresentare un Argomento di discussione
class Argomento(models.Model):
    # Definizioni delle scelte per i menu a tendina
    LIVELLI_IMPORTANZA = (
        ('A', 'A - Alto'),
        ('B', 'B - Medio'),
        ('C', 'C - Basso'),
    )
    CLASSIFICAZIONI = (
        ('Problema', 'Problema'),
        ('Problema con soluzione', 'Problema con soluzione'),
        ('Richiesta attività', 'Richiesta attività ad altro ente'),
        ('Informazione', 'Informazione'),
        ('Richiesta informazione', 'Richiesta informazione'),
    )
    STATI_RIUNIONE = (
        ('Rosso', 'Non trattato'),
        ('Giallo', 'In discussione'),
        ('Verde', 'Concluso'),
    )

    # Campi del database
    data_riunione = models.DateField()
    descrizione = models.TextField(help_text="Descrivi l'argomento in dettaglio.")
    importanza = models.CharField(max_length=1, choices=LIVELLI_IMPORTANZA, default='B')
    domanda_specifica = models.TextField(help_text="Qual è la domanda chiara a cui serve una risposta?")
    classificazione = models.CharField(max_length=50, choices=CLASSIFICAZIONI)
    creato_da = models.ForeignKey(User, on_delete=models.CASCADE, related_name='argomenti_creati')
    stato_in_riunione = models.CharField(max_length=10, choices=STATI_RIUNIONE, default='Rosso')
    data_creazione = models.DateTimeField(auto_now_add=True)
    archiviato = models.BooleanField(default=False)

    def __str__(self):
        return f"({self.get_importanza_display()}) {self.descrizione[:50]}..."

# Modello per rappresentare un'Attività (Action Item)
class Attivita(models.Model):
    # Scelte per lo stato di avanzamento
    STATI_AVANZAMENTO = (
        ('Da fare', 'Da fare'),
        ('In corso', 'In corso'),
        ('Completata', 'Completata'),
    )

    argomento = models.ForeignKey(Argomento, on_delete=models.CASCADE, related_name='attivita_correlate')
    descrizione = models.TextField()
    responsabile = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='attivita_assegnate')
    data_inizio = models.DateField()
    data_fine = models.DateField()
    stato_avanzamento = models.CharField(max_length=20, choices=STATI_AVANZAMENTO, default='Da fare')

    def __str__(self):
        return self.descrizione