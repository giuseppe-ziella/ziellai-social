from modelli import *
# Settimana 25-31 dicembre 2026: Natale, Santo Stefano, fine anno, Capodanno
# Gio 25 - Natale
single("natale-auguri", "25 dicembre", "Buon " + g("Natale."), "Oggi il telefono può aspettare. Auguri a chi festeggia e a chi è al lavoro, da Giuseppe e da Ziellai.", sz=130)
single("natale-sala", "La mia storia", "Tanti Natali " + g("passati in sala."), "18 anni da cameriere a direttore: so cosa vuol dire lavorare mentre gli altri festeggiano. Per questo costruisco strumenti per chi è dall'altra parte del bancone.", sz=96, eye_low=True)
single("natale-chiuso", "Pizzerie e ristoranti", "Locale chiuso? " + g("Il telefono risponde lo stesso."), "Nei giorni di festa l'assistente AI dice gli orari giusti e prende le prenotazioni per i giorni dopo. E si presenta sempre come intelligenza artificiale.", sz=92)
# Ven 26 - Santo Stefano
single("gennaio-turni", "Corrieri · Dopo Natale", "I turni di gennaio " + g("pronti prima di gennaio."), "Prepari turni e convocazioni nel gestionale: i driver li vedono dall'app, con orario e furgone. Niente catene di messaggi la sera prima.", sz=92)
single("stefano-pizza", "Santo Stefano", "Dopo due pranzi, " + g("stasera pizza."), "Se il telefono squilla mentre sei al forno, risponde l'assistente AI: prende l'ordine, lo ripete e te lo scrive nel gestionale.", sz=100, eye_low=True)
shot("ordini-sera", None, None, "Il gestionale", "Gli ordini della sera, " + g("in una schermata."), "Chi, dove, cosa e a che ora in forno. Quelli presi dall'assistente sono segnati con “AI”.", "r-ordini.png")
# Sab 27
single("capodanno-estetica", "Centri estetici", "Appuntamenti di Capodanno " + g("senza buchi."), "L'assistente AI fissa l'appuntamento, manda il promemoria e, se qualcuna disdice, sposta l'orario mentre tu sei con la cliente.", sz=90, eye_low=True)
T = 6
cover("bilancio-mezzi-1", "Corrieri · Fine anno", "Il bilancio dell'anno " + g("dei tuoi furgoni."), "4 domande da farsi prima del 31. Se non sai rispondere, a gennaio si ricomincia uguale.", 1, T)
for i, (t, d) in enumerate([
    ("Quali si sono fermati?", "Guasti, officina, giorni a piazzale. Ogni fermo ha una storia: è scritta da qualche parte?"),
    ("I danni hanno un nome?", "Ogni danno con foto, data e driver. Quelli senza nome li paga l'azienda."),
    ("Cosa scade nei prossimi mesi?", "Revisioni, assicurazioni, patenti, CQC. Meglio saperlo adesso che a mezzo fermo."),
    ("Quanto costa ogni mezzo?", "Non il totale della carta carburante: il costo per furgone, ogni 100 km."),
], 2):
    point(f"bilancio-mezzi-{i}", i, T, i - 1, t, d)
cta("bilancio-mezzi-6", 6, T, "Le risposte, " + g("in un posto solo."), "Mezzi, danni, scadenze e diari nel gestionale, con l'app per i driver.")
single("sab-forno", "Sabato sera", "L'orario giusto, " + g("non quello sperato."), "L'assistente AI propone l'orario di ritiro guardando quante pizze ha già il forno. Il cliente sa quando passare, tu non rincorri.", sz=96)
# Dom 28
single("dom-2027", "Domanda della domenica", "Cosa cambieresti " + g("nel 2027?"), "A chi gestisce driver e furgoni: una cosa sola che vorresti togliere dalla tua giornata. Scrivila nei commenti.", sz=104, eye_low=True)
single("dati-prova", "Come lavoriamo", "La demo si fa " + g("con dati di prova."), "Non ci servono i tuoi dati per farti vedere come funziona. Costruiamo sul tuo lavoro solo dopo il tuo ok.", sz=96)
for i, (k, t, s_, im, e) in enumerate([
    ("31 dicembre, 19:30", "Squilla. " + g("Hai le mani in pasta."), "La sera più lunga dell'anno.", None, True),
    ("Risponde", "“Buonasera, sono " + g("l'assistente AI.”"), "Lo dice subito: è un'intelligenza artificiale.", None, False),
    ("Prende l'ordine", "Ripete tutto, " + g("pizza per pizza."), "Indirizzo, citofono, orario possibile col forno di quella sera.", None, True),
    ("In cucina", "Comanda " + g("divisa per infornata."), "Schermata reale, dati di esempio.", "r-cucina.png", False),
    ("Ziellai", "Prova " + g("la demo gratuita."), "Link in bio · ziellai.com", None, True),
], 1):
    scene(f"r-capodanno-{i}", k, t, s_, e, im)
# Lun 29
single("lun-officina", "Flotta · Tra le feste", "Furgoni fermi? " + g("Mandali in officina."), "Tagliandi e riparazioni segnati nel gestionale adesso, così a gennaio ripartono tutti pronti.", sz=100, eye_low=True)
single("concessionarie", "Concessionarie", "Il test drive " + g("si chiede di sera."), "A salone chiuso risponde l'assistente AI: raccoglie nome, modello e orario preferito e te lo lascia scritto per la mattina.", sz=96)
T = 6
cover("capodanno-domande-1", "Pizzerie · Capodanno", "4 domande che " + g("arriveranno al telefono."), "E come risponde l'assistente AI, con le informazioni del tuo locale.", 1, T)
for i, (t, d) in enumerate([
    ("“Siete aperti il 31?”", "Dice gli orari delle feste che hai scritto tu. Li cambi una volta, vale per tutte le chiamate."),
    ("“A che ora posso ritirare?”", "Propone un orario guardando il carico del forno, non a caso."),
    ("“Avete posto per 10?”", "Prende la richiesta di prenotazione con nome, numero e orario."),
    ("“Fate senza glutine?”", "Risponde solo con quello che c'è nel tuo menù. Se non lo sa, non inventa: prende nota e ti avvisa."),
], 2):
    point(f"capodanno-domande-{i}", i, T, i - 1, t, d)
cta("capodanno-domande-6", 6, T, "Fagli tu " + g("le domande difficili."), "Nella demo lo chiami tu, con il tuo menù.")
# Mar 30
single("mar-nuovi-driver", "Corrieri · Gennaio", "Nuovi driver? " + g("Partono già in ordine."), "Patente e CQC inserite una volta, scadenze ricordate dal gestionale. Dal primo giorno il driver vede turni e furgone sull'app.", sz=96)
single("mar-sito", "Due minuti", "Tra un pranzo e l'altro, " + g("prova la nostra AI."), "Su ziellai.com/futuristico le dici che lavoro fai e ti mostra come può aiutarti. Si presenta come intelligenza artificiale.", sz=92, eye_low=True)
single("mar-aggiornami", "Pizzerie · Domani è il 31", "“A che punto è " + g("la mia pizza?”"), "Il cliente scrive “aggiornami” su WhatsApp e riceve da solo gli aggiornamenti dell'ordine. Il telefono resta libero per chi ordina.", sz=100)
# Mer 31 - San Silvestro
single("ultimo-giro", "31 dicembre", "L'ultimo giro " + g("dell'anno."), "Grazie a driver, coordinatori e magazzinieri che chiudono il 2026 sulla strada.", sz=110, eye_low=True)
single("sansilvestro-forno", "Pizzerie · Stasera", "Tutti vogliono la pizza " + g("alla stessa ora."), "Il forno ha un limite. L'assistente AI lo conosce e distribuisce gli orari, così le pizze escono calde e nessuno aspetta un'ora.", sz=92)
single("buon-anno", "Ziellai", "Buon " + g("2027."), "Da Giuseppe e da Ziellai: grazie a chi ci ha seguito. Ci vediamo a gennaio, con il telefono un po' più leggero.", sz=140)
render()
print("ok", len(PAGES))
