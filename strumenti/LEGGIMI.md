# Come si prepara una settimana di post

1. `cd strumenti` e copia `esempio_batch4.py` in un nuovo file (es. `settimana_2026-12-28.py`).
2. Scrivi i post con le funzioni di `modelli.py`: `single` (foto), `cover` + `point` + `cta` (carosello), `scene` (fotogrammi 1080x1920 per i reel), `shot` (post con una schermata vera del gestionale da `schermate/`).
3. `python3 settimana_....py` crea i JPG in `strumenti/out/`.
4. Reel: un mp4 per fotogramma (ffmpeg, zoom leggero, 30 fps, libx264 -preset veryfast), concat con `-c copy`, poi musica `musica/base-1.mp3` con dissolvenze.
5. Copia i file in `media/AAAA-MM-GG/` e scrivi un JSON per post in `coda/AAAA-MM-GG_N.json` (N: 1 = 8:30, 2 = 13:00, 3 = 19:00). Formati: vedi i file già in `coda/`.
6. Commit e push su `main`: lo scenario Make li pubblica da solo.

Regole: niente statistiche, clienti o risultati inventati; non nominare TDU, concorrenti o potenziali clienti; se si cita Amazon aggiungere "Ziellai è un'azienda indipendente e non è affiliata ad Amazon"; l'assistente si presenta sempre come intelligenza artificiale; le schermate del gestionale vanno indicate come "dati di esempio".
