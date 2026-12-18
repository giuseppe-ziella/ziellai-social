from modelli import *
# Ven 18
single("ven-sera-telefono", "Venerdì sera", "Il weekend più pieno " + g("inizia stasera."), "Cene di Natale, asporto, tavoli da 12. Se il telefono squilla mentre sei al forno, l'assistente AI prende l'ordine e te lo scrive nel gestionale.", sz=96, eye_low=True)
single("ferie-dicembre", "Corrieri · Dicembre", "Ferie e picchi " + g("nello stesso mese."), "Richieste di ferie dall'app, turni e convocazioni nello stesso gestionale: vedi subito chi c'è e chi manca, prima di promettere un giro.", sz=96)
# Sab 19
single("sab-prenotazioni", "Sabato", "Prenotazioni per le feste " + g("anche a mezzanotte."), "L'assistente risponde a qualsiasi ora, segna il tavolo e ti lascia tutto scritto. E dice sempre di essere un'intelligenza artificiale.", sz=96)
T = 6
cover("pacchi-1", "Corrieri · Picco di dicembre", "4 cose da preparare " + g("prima del picco."), "Quello che in 9 anni di trasporti ho visto fare la differenza.", 1, T)
for i, (t, d) in enumerate([
    ("Documenti in regola", "Patenti, CQC, revisioni: controlla le scadenze adesso, non a giro iniziato."),
    ("Mezzi pronti", "Danni segnalati con foto e manutenzioni fatte. Un furgone fermo a dicembre pesa doppio."),
    ("Turni chiari", "Convocazioni la sera prima, con orario e furgone. Meno telefonate alle 6."),
    ("Diario di bordo", "Ogni giorno chiuso e firmato. Le contestazioni arrivano dopo, i dati servono adesso."),
], 2):
    point(f"pacchi-{i}", i, T, i - 1, t, d)
cta("pacchi-6", 6, T, "Il gestionale " + g("li tiene insieme."), "Turni, mezzi, documenti e diari nello stesso posto, con l'app per i driver.")
for i, (k, t, s_, im, e) in enumerate([
    ("Sabato, 21:00", "Il fattorino è " + g("al banco."), "“Qual è la prossima?”", None, True),
    ("Sul telefono", "Consegna " + g("pronta."), "Indirizzo, citofono, quanto incassare. Dati di esempio.", "r-fattorino.png", False),
    ("Tocca", "“La prendo " + g("io.”"), "Il locale sa chi sta consegnando cosa.", None, True),
    ("Ziellai", "Prova " + g("la demo gratuita."), "Link in bio · ziellai.com", None, False),
], 1):
    scene(f"r-fattorino-{i}", k, t, s_, e, im)
# Dom 20
single("dom-conto", "Domenica", "Quante chiamate " + g("hai perso ieri?"), "Apri il registro del telefono e guarda le ore di punta di ieri sera. Scrivi il numero nei commenti, senza vergogna.", sz=104, eye_low=True)
single("menu-feste", "Pizzerie e ristoranti", "Menù delle feste? " + g("L'assistente lo sa."), "Aggiorni il menù una volta e l'assistente risponde con piatti, prezzi e orari giusti. I prezzi li ricalcola il sistema, non l'AI.", sz=96)
single("perche-ziellai", "La mia storia", "Non veniamo dall'informatica. " + g("Veniamo dal tuo lavoro."), "18 anni in sala, 9 nei trasporti. Costruisco gli strumenti che avrei voluto avere io.", sz=88, eye_low=True)
# Lun 21
single("lun-turni", "Corrieri · Lunedì", "La settimana di Natale " + g("in un colpo d'occhio."), "Chi lavora, con quale furgone, chi è in ferie. Nel gestionale, aggiornato, senza fogli Excel che girano su WhatsApp.", sz=92)
single("estetica-feste", "Centri estetici", "Il telefono squilla " + g("durante la piega."), "Sotto le feste tutte vogliono un appuntamento. L'assistente AI li fissa, li sposta e manda il promemoria mentre lavori.", sz=96, eye_low=True)
single("demo-gennaio", "Gennaio", "Ripartire a gennaio " + g("con meno telefonate."), "Prenota adesso la demo: ci racconti come lavori e ti mostriamo l'assistente con dati simili ai tuoi. Gratuita e senza impegno.", sz=96)
# Mar 22
single("mar-scadenze", "Flotta", "Scade a gennaio? " + g("Lo sai già adesso."), "Il gestionale ti avvisa in anticipo delle scadenze di patenti, CQC, revisioni e assicurazioni. Non a mezzo fermo.", sz=100, eye_low=True)
T = 5
cover("asporto-feste-1", "Pizzerie · Asporto", "Ordini delle feste " + g("senza foglietti."), "3 errori che l'assistente AI evita al telefono.", 1, T)
for i, (t, d) in enumerate([
    ("Aggiunte dimenticate", "Ripete l'ordine pizza per pizza prima di chiudere."),
    ("Indirizzi a metà", "Chiede via, civico, citofono e scala, ogni volta."),
    ("Orari impossibili", "Propone l'orario guardando quante pizze ha già il forno."),
], 2):
    point(f"asporto-feste-{i}", i, T, i - 1, t, d)
cta("asporto-feste-5", 5, T, "Sentilo " + g("al telefono."), "Nella demo lo chiami tu, con il tuo menù.")
single("mar-domanda", "Domanda", "Qual è la serata " + g("più pesante di dicembre?"), "Per il tuo locale o per la tua squadra di corrieri. Scrivila nei commenti.", sz=104)
# Mer 23
single("mer-app", "App autisti", "Il driver timbra " + g("con un QR."), "Ingresso, partenza, rientro, uscita: nell'ordine giusto, dal telefono. In ufficio vedi tutto senza rincorrere nessuno.", sz=104, eye_low=True)
single("mer-sito", "Prova tu", "Parla con " + g("la nostra AI."), "Su ziellai.com/futuristico le dici che lavoro fai e ti mostra come funziona per te. Anche a voce.", sz=108)
single("mer-sera", "Antivigilia", "Stasera chi risponde " + g("al telefono?"), "L'ultima serata piena prima di Natale. L'assistente AI può rispondere quando tu non puoi.", sz=104, eye_low=True)
# Gio 24
single("vigilia-mattina", "Vigilia", "Ultimi giri, " + g("ultime consegne."), "Buon lavoro a tutti i corrieri che oggi corrono per far arrivare i regali in tempo.", sz=104)
single("vigilia-pranzo", "Vigilia", "Grazie a chi lavora " + g("mentre gli altri festeggiano."), "Pizzaioli, camerieri, fattorini, driver. Il nostro lavoro è darvi una mano.", sz=96, eye_low=True)
single("buone-feste", "Ziellai", "Buone " + g("feste."), "Da Giuseppe e da Ziellai. Ci rivediamo dopo Natale, con nuove idee per lavorare meglio.", sz=130)
render()
print("ok", len(PAGES))
