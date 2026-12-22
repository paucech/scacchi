# Lezioni di scacchi

Sito statico con 27 lezioni per principianti (12 aperture, 7 di mediogioco, 8 finali), un ripasso delle regole e un percorso consigliato in sette tappe.
Ogni lezione si segue mossa per mossa sulla scacchiera. Nei punti chiave si sceglie tra due risposte.
I suoni uniscono colpi di legno registrati (`campioni.js`) e note generate dal browser (`suoni.js`). Suoni e lezioni finite sono ricordati solo sul dispositivo di chi visita.

## Pubblicarlo

Su GitHub: **Settings → Pages → Build and deployment → Deploy from a branch**, ramo `main`, cartella `/ (root)`, poi **Save**.
Per provarlo sul computer basta aprire `index.html`.

## Modificare le lezioni

I testi e le mosse sono in `strumenti/lezioni.py`. Dopo una modifica:

    pip install -U chess
    python3 strumenti/genera.py

Poi aumenta il numero dopo `?v=` in `index.html`, così i browser scaricano i file nuovi.
Il programma si ferma se una mossa è illegale, altrimenti riscrive `lezioni.js`.

Le partite celebri della pagina iniziale sono in `strumenti/partite.pgn`: titolo in `Event`, giocatori e luogo in `Site`, nota in `Annotator`.
Il percorso consigliato è la lista `PERCORSO` all'inizio di `app.js`.

## Da dove vengono i contenuti

- Le fonti di ogni lezione sono elencate in fondo alla lezione stessa.
- Nomi e linee delle aperture: [lichess-org/chess-openings](https://github.com/lichess-org/chess-openings) (CC0).
- Partite famose: archivi PGN Mentor e Chess Nostalgia, dalla copia in [rozim/ChessData](https://github.com/rozim/ChessData).
- Percentuali delle risposte: circa 19.000 partite Lichess tra dilettanti, [tidytuesday 2024-10-01](https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-10-01). Compaiono solo dove ci sono almeno 30 partite.
- Le posizioni sono state controllate con Stockfish.

## Sorpresa

`sorpresa.js`: nella partita dell'Opera, alla mossa 13.Txd7, o con tre tocchi veloci su una torre. Il personaggio è originale e la voce è quella del dispositivo: è un omaggio al tormentone di [GothamChess](https://www.youtube.com/@GothamChess), che non è coinvolto nel sito.

## Licenze di terzi

- Pezzi: Colin M.L. Burnett, tripla licenza GFDL, BSD e GPL.
- Colpi di legno: Kenney, "Impact Sounds" (kenney.nl), pubblico dominio (CC0).
- Carattere Archivo: SIL Open Font License, vedi `font/LICENZA-OFL.txt`.
