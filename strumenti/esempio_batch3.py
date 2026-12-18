from modelli import *
# Gio 10 sera
single("sito-ai", "Novità", "Il nostro sito " + g("ti risponde."), "Abbiamo messo un'intelligenza artificiale dentro ziellai.com. Le parli o le scrivi che lavoro fai, e lei ti mostra come funziona per te.",
       f'<div style="align-self:flex-start;padding:24px 36px;border-radius:20px;background:linear-gradient(90deg,#22D3EE,#60A5FA);color:#06101F;font-size:32px;font-weight:700">ziellai.com/futuristico →</div>', 104, True)
# Ven 11
single("chi-lavora-domani", "Corrieri · Venerdì sera", "“Domani " + g("chi lavora?”"), "Con le convocazioni nell'app ogni driver sa già dalla sera prima turno, orario e furgone assegnato. Niente catene di messaggi alle 6 del mattino.", sz=108)
T = 6
cover("percorso-1", "Pizzerie · Come funziona", "Il percorso di un ordine, " + g("dalla chiamata alla porta."), "Con le schermate vere del gestionale Ziellai Ristoranti.", 1, T, 88)
point("percorso-2", 2, T, 1, "Risponde l'assistente AI", "Dice subito che è un'intelligenza artificiale, prende l'ordine e propone l'orario in base a quante pizze ha già il forno.", "“Pizzeria Da Mario, sono l'assistente virtuale, un'intelligenza artificiale. Cosa le preparo?”")
shot("percorso-3", 3, T, "2 · La comanda", "Arriva nel " + g("gestionale."), "Indirizzo, citofono, note e pagamento. I prezzi li ricalcola il sistema dal tuo menù.", "r-ordini.png")
shot("percorso-4", 4, T, "3 · La cucina", "Pizze divise " + g("per infornata."), "Il pizzaiolo tocca “Inforna”, poi “Pronta”. Tutto il locale sa a che punto è.", "r-cucina.png")
shot("percorso-5", 5, T, "4 · Il fattorino", "La prende " + g("dal telefono."), "Indirizzo, citofono, quanto incassare e il resto da portare.", "r-fattorino.png", True)
cta("percorso-6", 6, T, "Guardalo " + g("dal vivo."), "Su ziellai.com/futuristico, oppure in una demo con il tuo menù.")
single("venerdi-forno", "Venerdì, 20:30", "Il forno è pieno. " + g("Il telefono squilla."), "Chi lascia le pizze per rispondere? Con l'assistente AI nessuno: risponde lui, e la comanda arriva già scritta.", sz=98, eye_low=True)
# Sab 12
single("scadenze", "Flotta e personale", "Patente, CQC, revisione: " + g("chi se ne ricorda?"), "Il gestionale controlla da solo le scadenze di persone e mezzi e ti avvisa in anticipo. Non quando il furgone è già fermo.", sz=92)
for i, (k, t, s_, im, e) in enumerate([
    ("Sabato, 20:40", "Il telefono " + g("squilla."), "Forno pieno, sala piena.", None, True),
    ("Risponde l'AI", "Si presenta " + g("e prende l'ordine."), "Dice che è un'intelligenza artificiale. Cosa, a che ora, ritiro o consegna.", None, False),
    ("In un attimo", "La comanda è " + g("nel gestionale."), "Dati di esempio.", "r-ordini.png", True),
    ("In cucina", "Divisa " + g("per infornata."), "Inforna, pronta.", "r-cucina.png", False),
    ("Ziellai", "Prova " + g("la demo gratuita."), "Link in bio · ziellai.com", None, True),
], 1):
    scene(f"r-percorso-{i}", k, t, s_, e, im)
single("mentre-impasti", "Sabato sera", "Mentre impasti, " + g("risponde lei."), "L'assistente prende asporto e prenotazioni con il tuo menù e i tuoi orari. E dice sempre di essere un'intelligenza artificiale.", sz=104, eye_low=True)
# Dom 13
single("dieci-minuti", "Domenica mattina", "10 minuti per sapere " + g("quanto vale il tuo telefono."), "Registro chiamate, ultime 4 settimane, solo le ore di punta. Conta quelle senza risposta e moltiplica per uno scontrino medio.", sz=88)
T = 5
cover("contare2-1", "Come promesso", "Le chiamate perse, " + g("contate bene."), "3 errori da evitare quando fai il conto.", 1, T)
for i, (t, d) in enumerate([
    ("Non contare chi hai richiamato", "Se l'hai sentito dopo, non è perso. Toglilo dalla lista."),
    ("Non mescolare le ore vuote", "Martedì alle 16 non conta. Guarda le serate in cui il forno è pieno."),
    ("Non gonfiare lo scontrino", "Usa un ordine medio vero, non quello del tavolo da 8."),
], 2):
    point(f"contare2-{i}", i, T, i - 1, t, d)
cta("contare2-5", 5, T, "Fai il conto " + g("con i tuoi numeri."), "Su ziellai.com/futuristico c'è il calcolatore. È una stima, non una promessa.")
single("tavolo-vuoto", "La mia storia", "Ogni chiamata persa " + g("è un tavolo vuoto."), "L'ho imparato in 18 anni di sala, da cameriere a direttore. Ziellai nasce da lì.", sz=104, eye_low=True)
# Lun 14
single("diario-firmato", "Corrieri · Lunedì", "Il diario di venerdì " + g("è firmato?"), "Con il diario guidato nell'app, ogni turno si chiude con la firma sul telefono e un PDF archiviato per sede e data.", sz=104)
single("concessionarie", "Concessionarie", "La richiesta del sabato " + g("la leggi lunedì?"), "L'assistente AI risponde sulle auto disponibili, fissa prove e visite e avvisa subito il commerciale.", sz=96, eye_low=True)
single("prima-demo", "Il nostro metodo", "Prima lo vedi " + g("funzionare."), "Una demo con dati di prova. Si costruisce solo dopo il tuo ok, a piccoli passi, senza fermare il lavoro.", sz=108)
# Mar 15
single("app-driver", "App autisti", "Si apre dal telefono. " + g("Niente installazioni complicate."), "iPhone o Android: turni, timbrature con QR, diario di bordo e foto del mezzo nella stessa app.", sz=90, eye_low=True)
T = 5
cover("non-sa-1", "Assistente AI", "E se il cliente chiede " + g("una cosa che non sa?"), "Cosa fa l'assistente quando non ha la risposta.", 1, T)
for i, (t, d) in enumerate([
    ("Non inventa", "Risponde solo con le informazioni del tuo locale: menù, orari, servizi."),
    ("Prende nota e ti avvisa", "La richiesta arriva a te, scritta, con il numero da richiamare."),
    ("Oppure ti passa la chiamata", "Se serve una persona, la chiamata arriva a te o a chi decidi."),
], 2):
    point(f"non-sa-{i}", i, T, i - 1, t, d)
cta("non-sa-5", 5, T, "Mettilo " + g("alla prova."), "Durante la demo chiamalo tu e fagli le domande più difficili.")
single("stesso-numero", "Assistente telefonico", "Non serve " + g("cambiare numero."), "Può rispondere a tutte le chiamate, solo quando sei occupato o solo fuori orario. Decidi tu.", sz=108)
# Mer 16
single("piu-sedi", "Trasporti", "Più sedi, " + g("un solo sistema."), "Ognuno vede solo quello che gli compete: il driver i suoi turni, il responsabile la sua sede, tu tutto. Backup ogni notte.", sz=108, eye_low=True)
shot("cucina-tablet", None, None, "Pizzerie · In cucina", "Il pizzaiolo vede " + g("cosa infornare."), "Le comande divise per orario di forno, con il carico del forno sempre sotto gli occhi.", "r-cucina.png")
single("natale", "Dicembre", "Le serate più piene " + g("dell'anno."), "Cene, asporto, prenotazioni per le feste. Chi risponde al telefono nel tuo locale? Scrivilo nei commenti.", sz=104, eye_low=True)

render()
print("ok", len(PAGES))
