"""Contenuto delle lezioni. Dopo una modifica: python3 strumenti/genera.py

Ogni esempio è un PGN: {commenti}, (varianti) = bivi, [%cal Ge2e4] = freccia, [%csl Rf7] = casa evidenziata,
[%csl Bd4] = pallino "può andare qui" (lo scrive punti()).
Nel PGN i pezzi usano le lettere inglesi (K Q R B N); il sito le mostra in italiano (R D T A C).
"""
import chess

W = "https://en.wikipedia.org/wiki/"
C = "https://www.chess.com/"
LICHESS = ("Lichess, archivio delle aperture", "https://github.com/lichess-org/chess-openings")
PGNMENTOR = ("PGN Mentor, archivio di partite (copia su GitHub)", "https://github.com/rozim/ChessData")



def punti(fen, casa):
    """Segna tutte le mosse legali del pezzo nella casa indicata. Nel FEN deve toccare a lui."""
    s = chess.parse_square(casa)
    arrivi = {chess.square_name(m.to_square) for m in chess.Board(fen).legal_moves if m.from_square == s}
    assert arrivi, (fen, casa)
    return "[%csl " + ",".join("B" + a for a in sorted(arrivi)) + "]"


LEZIONI = [
# ───────────────────────────── REGOLE ─────────────────────────────
dict(id="regole", cat="regole", titolo="Ripasso delle regole", lato="w",
 sommario="Movimenti, arrocco, en passant, promozione, matto e patta. Da leggere se hai un dubbio.",
 idee=[("Come si vince", "Con lo scacco matto: il re è attaccato e nessuna mossa legale lo salva. Si vince anche se l'avversario abbandona."),
       ("Come si pareggia", "Per accordo, per stallo o se nessuno può più dare matto. Si può chiedere la patta anche quando la stessa posizione si presenta tre volte, o dopo cinquanta mosse a testa senza catture né mosse di pedone.")],
 esempi=[
  dict(titolo="I pezzi", fen="7k/8/8/8/8/8/8/RNBQK3 w - - 0 1", pgn="{Premi Avanti: a ogni mossa i pallini mostrano dove può andare il pezzo appena mosso.} "
   "1. Ra4 {La torre va in linea retta, quanto vuole, finché non trova un ostacolo. Se è un pezzo avversario, può catturarlo. " + punti("7k/8/8/8/R7/8/8/1NBQK3 w - - 0 1", "a4") + "} Kg8 "
   "2. Bf4 {L'alfiere va in diagonale. Resta per tutta la partita sulle case dello stesso colore. " + punti("6k1/8/8/8/R4B2/8/8/1N1QK3 w - - 0 1", "f4") + "} Kh8 "
   "3. Nc3 {Il cavallo si muove a L: due case in una direzione e una di lato. È l'unico pezzo che salta gli altri. " + punti("7k/8/8/8/R4B2/2N5/8/3QK3 w - - 0 1", "c3") + "} Kg8 "
   "4. Qd4 {La donna unisce torre e alfiere: è il pezzo più potente. " + punti("6k1/8/8/8/R2Q1B2/2N5/8/4K3 w - - 0 1", "d4") + "} Kf7 "
   "5. Kf2 {Il re va in ogni direzione, ma di una casa sola e mai dove verrebbe attaccato. " + punti("8/5k2/8/8/R2Q1B2/2N5/5K2/8 w - - 0 1", "f2") + "} *"),
  dict(titolo="Il pedone", fen="4k3/8/8/3p4/8/8/4P3/4K3 w - - 0 1", pgn="{Il pedone avanza di una casa. Solo dalla casa iniziale può fare due passi. " + punti("4k3/8/8/3p4/8/8/4P3/4K3 w - - 0 1", "e2") + "} "
   "1. e4 {Due passi. Se davanti c'è un pezzo, il pedone è bloccato: non cattura in avanti.} dxe4 {Il pedone cattura in diagonale, di una casa. È l'unico pezzo che cattura in modo diverso da come si muove.} *"),
  dict(titolo="Promozione", fen="8/4P1k1/8/8/8/8/8/4K3 w - - 0 1", pgn="{Il pedone è a un passo dall'ultima traversa. [%cal Ge7e8]} "
   "1. e8=Q {Arrivato in fondo, diventa subito donna, torre, alfiere o cavallo. Quasi sempre si sceglie la donna, anche se ne hai già una.} (1. e8=N+ {Si può scegliere anche il cavallo, e qui darebbe scacco. Ma con un solo cavallo non si dà matto: serve solo in casi rari. [%cal Re8g7]}) *"),
  dict(titolo="Arrocco", fen="r3k2r/pppq1ppp/8/8/8/8/PPP2PPP/R3K2R w KQkq - 0 1", pgn="{Il re fa due passi verso la torre e la torre lo scavalca. Qui il Bianco può arroccare solo corto: la donna nera controlla d1, dove il re dovrebbe passare. [%cal Ge1g1,Rd7d1]} "
   "1. O-O {Arrocco corto. Vale solo se re e torre non hanno mai mosso e tra loro non c'è nessuno.} O-O-O {Arrocco lungo. Il re non può partire da una casa sotto scacco, attraversarne una attaccata o finirci.} *"),
  dict(titolo="En passant", fen="4k3/3p4/8/4P3/8/8/8/4K3 b - - 0 1", pgn="{Tocca al Nero, che vuole superare il pedone bianco con due passi. [%cal Gd7d5]} "
   "1... d5 {I due pedoni sono affiancati.} 2. exd6 {Il Bianco cattura come se il pedone avesse fatto un passo solo. Si può fare soltanto alla mossa subito dopo.} *"),
  dict(titolo="Scacco e matto", fen="6k1/5ppp/8/8/8/8/8/R3K3 w - - 0 1", pgn="{Quando il re è sotto scacco bisogna rimediare subito: spostarlo, mettere un pezzo in mezzo o catturare chi attacca.} "
   "1. Ra8# {Qui nessuno dei tre rimedi è possibile: è scacco matto e la partita finisce. [%cal Ra8g8]} *"),
  dict(titolo="Stallo", fen="7k/5K2/8/6Q1/8/8/8/8 w - - 0 1", pgn="{Il Bianco sta vincendo, ma deve scegliere bene la mossa.} "
   "1. Qh5# {Matto: il re è attaccato e non ha case. [%cal Rh5h8]} (1. Qg6?? {Stallo: il Nero non è sotto scacco ma non ha mosse. È patta, e il Bianco butta via la vittoria. [%csl Rg7,Rg8,Rh7]}) *")],
 ricorda=["Niente arrocco se il re o quella torre hanno già mosso, anche se sono tornati al loro posto.", "La cattura en passant vale solo per una mossa.", "Prima di chiudere una partita vinta, controlla che l'avversario abbia ancora una mossa."],
 fonti=[("FIDE, Laws of Chess (dal 2023)", "https://handbook.fide.com/chapter/E012023")]),

# ───────────────────────────── APERTURE ─────────────────────────────
dict(id="principi", cat="aperture", titolo="I principi dell'apertura", lato="w",
 sommario="Centro, sviluppo, arrocco: le regole che valgono in ogni partita.",
 idee=[("Bianco", "Muovi per primo: usa il vantaggio per occupare il centro e sviluppare con minacce."),
       ("Nero", "Contendi subito il centro e sviluppa allo stesso ritmo. Arroccare presto vale quanto per il Bianco.")],
 esempi=[dict(pgn="""1. e4 {Un pedone al centro: controlla d5 e f5 e apre la strada alla donna e all'alfiere. [%cal Ge4d5,Ge4f5]} e5 {Il Nero fa lo stesso e reclama la sua parte di centro.}
 2. Nf3 {Prima i pezzi leggeri, cioè cavalli e alfieri. Questo cavallo si sviluppa verso il centro e attacca il pedone e5. [%cal Rf3e5]} Nc6 {Si difende sviluppando un pezzo: una mossa, due scopi. [%cal Gc6e5]}
 3. Bc4 {L'alfiere esce su una diagonale attiva e guarda f7, il punto più debole del Nero: lo difende solo il re. [%cal Gc4f7]} Bc5 {Stesso principio dall'altra parte: l'alfiere guarda f2. [%cal Gc5f2]}
 4. O-O {Arrocco. Il re va al sicuro e la torre entra in gioco: conviene farlo entro le prime dieci mosse.} Nf6 {Il Nero sviluppa e attacca e4, preparando anche il suo arrocco. [%cal Rf6e4]}
 5. d3 {Difende e4 e libera l'alfiere in c1. Nessun pezzo ha mosso due volte. [%cal Gd3e4]} d6 {Il Nero difende e5 e apre la diagonale dell'altro alfiere.}
 6. c3 {Prepara la spinta in d4 e lascia una casa di ritirata all'alfiere. [%cal Gc3d4]} O-O {Entrambi i re sono al sicuro. L'apertura è quasi finita: mancano i pezzi del lato di donna e le torri da collegare.} *""")],
 ricorda=["Occupa il centro con uno o due pedoni.", "Cavalli e alfieri prima di donna e torri.", "Non muovere due volte lo stesso pezzo senza motivo.", "Non portare fuori la donna troppo presto.", "Arrocca presto, poi collega le torri."],
 fonti=[("Chess.com, The Principles of the Opening", C+"article/view/the-principles-of-the-opening"), LICHESS]),

dict(id="barbiere", cat="aperture", titolo="Il matto del barbiere e come fermarlo", lato="b",
 sommario="La trappola più comune tra principianti. Impari a riconoscerla e a respingerla.",
 idee=[("Bianco", "Donna e alfiere puntano insieme su f7. Se il Nero para bene, però, la donna uscita presto diventa un bersaglio: meglio non basare le tue partite su questa trappola."),
       ("Nero", "Difendi e5, chiudi la strada verso f7, poi sviluppati attaccando la donna.")],
 esempi=[dict(pgn="""1. e4 e5 2. Bc4 {L'alfiere guarda f7. Da qui il Bianco può ancora portare la donna in h5 o in f3. [%cal Rc4f7]}
 (2. Qh5 {La donna esce subito e attacca e5. [%cal Rh5e5]} Nc6 {La risposta più pulita: sviluppa e difende e5. [%cal Gc6e5]}
  3. Bc4 {Ora la minaccia è vera: la donna cattura in f7 ed è matto. [%cal Rh5f7,Rc4f7]} g6 {Blocca la strada verso f7 e attacca la donna. [%cal Gg6h5]}
  (3... Nf6?? {Sembra naturale perché attacca la donna, ma dimentica f7.} 4. Qxf7# {Matto. La donna è protetta dall'alfiere, quindi il re non può catturarla. [%cal Rc4f7]})
  4. Qf3 {Il Bianco ci riprova sulla colonna f. [%cal Rf3f7]} Nf6 {Chiude la colonna sviluppando il cavallo. Il Nero ha due pezzi in gioco, il Bianco ha perso tempo con la donna. [%cal Gf6e4]})
 2... Nf6 {La risposta più usata: sviluppa, attacca e4 e toglie la casa h5 alla donna. Il matto del barbiere non è più possibile. [%cal Rf6e4,Gf6h5]}
 3. d3 {Il Bianco difende e4 e la partita diventa normale. [%cal Gd3e4]} Nc6 {Il Nero ha sviluppato due cavalli senza correre rischi.} *""")],
 ricorda=["Quando donna e alfiere guardano f7, fermati e cerca la minaccia.", "Contro Dh5: prima Cc6, poi g6, poi Cf6.", "Respinto l'attacco, chi ha mosso la donna troppo presto di solito resta indietro."],
 fonti=[("Wikipedia, Scholar's mate", W+"Scholar%27s_mate"), LICHESS]),

dict(id="italiana", cat="aperture", titolo="Partita Italiana", lato="w",
 sommario="Per il Bianco contro 1...e5. Sviluppo naturale e idee chiare.",
 idee=[("Bianco", "Sviluppati, arrocca, sostieni il centro con c3 e d3 e spingi in d4 quando sei pronto."),
       ("Nero", "Rispecchia lo sviluppo, tieni e5 e cerca la spinta liberatoria in d5.")],
 esempi=[dict(pgn="""1. e4 e5 2. Nf3 {Attacca e5. [%cal Rf3e5]} Nc6 {Lo difende.} 3. Bc4 {Ecco l'Italiana: l'alfiere punta f7 e il Bianco è pronto ad arroccare. [%cal Gc4f7]}
 Nf6 {Difesa dei due cavalli: il Nero attacca subito e4. [%cal Rf6e4]}
 (3... Bc5 {Giuoco Piano: il Nero sviluppa l'alfiere allo stesso modo. [%cal Gc5f2]} 4. c3 {Prepara d4. [%cal Gc3d4]} Nf6 {Attacca e4. [%cal Rf6e4]}
  5. d3 {Versione tranquilla, il Giuoco Pianissimo: si difende e4 e si rimanda d4. [%cal Gd3e4]}
  d6 {La risposta più comune: solida, difende e5.} (5... O-O {Il Nero arrocca prima di decidere cosa fare al centro.} 6. O-O {Anche il Bianco mette il re al sicuro.} d5 {La spinta liberatoria: il Nero apre il centro.} 7. exd5 Nxd5 {Il cavallo riprende, ma ora e5 ha perso un difensore.} 8. Re1 {La torre preme sul pedone e5, che ora va difeso. [%cal Re1e5]})
  6. Nbd2 {Il cavallo andrà in f1 e poi in g3, verso il re avversario. [%cal Gd2f1,Gf1g3]} O-O 7. O-O {Posizione equilibrata. Il piano del Bianco: Te1, Cf1, Cg3 e infine d4.})
 4. d3 {La mossa tranquilla: difende e4 ed evita complicazioni. [%cal Gd3e4]} Bc5 {Si torna alle posizioni del Giuoco Piano.}
 (4... d5 {Il Nero apre subito il centro.} 5. exd5 {Cambio al centro.} Nxd5 {Il cavallo riprende e lascia scoperto e5.} 6. O-O {Il re al sicuro prima che si aprano le linee.} Be7 {Il Nero prepara l'arrocco.} 7. Re1 {La torre attacca e5: il Nero deve difenderlo. [%cal Re1e5]})
 5. c3 {Toglie d4 al cavallo nero e prepara la spinta. [%cal Gc3d4]} d6 {Il Nero sostiene e5.} 6. O-O O-O {Entrambi hanno sviluppato e arroccato. Ora inizia il mediogioco.} *""")],
 ricorda=["Alfiere in c4, pedoni in c3 e d3, re arroccato.", "Spingi in d4 solo dopo averlo preparato.", "Se il Nero gioca d5 presto, metti la torre in e1 e attacca e5."],
 fonti=[("Chess.com, Italian Game", C+"openings/Italian-Game"), ("Wikipedia, Giuoco Piano", W+"Giuoco_Piano"), ("Wikipedia, Two Knights Defense", W+"Two_Knights_Defense"), LICHESS]),

dict(id="scozzese", cat="aperture", titolo="Partita Scozzese", lato="w",
 sommario="Per il Bianco contro 1...e5, se vuoi aprire subito il centro.",
 idee=[("Bianco", "Apri il centro alla terza mossa e approfitta dello spazio per sviluppare in fretta."),
       ("Nero", "Attacca il cavallo in d4 mentre sviluppi, per esempio con 4...Ac5. Se cambi i cavalli, poi gioca 5...Df6.")],
 esempi=[dict(pgn="""1. e4 e5 2. Nf3 Nc6 3. d4 {La Scozzese: il Bianco apre il centro senza aspettare. [%cal Rd4e5]} exd4 {La risposta normale.} 4. Nxd4 {Il cavallo riprende e domina il centro.}
 Nxd4 {La scelta più comune tra dilettanti, ma aiuta il Bianco.}
 (4... Bc5 {Sviluppa e attacca il cavallo in d4. [%cal Rc5d4]} 5. Be3 {Difende il cavallo sviluppando un altro pezzo. [%cal Ge3d4]} Qf6 {Aggiunge un attaccante su d4. [%cal Rf6d4]} 6. c3 {Secondo difensore: d4 regge. [%cal Gc3d4]} Nge7 {Il cavallo passa da qui perché f6 è occupata dalla donna. La posizione è equilibrata.})
 5. Qxd4 {Qui la donna al centro è forte: il cavallo che poteva scacciarla è stato appena cambiato.}
 Nf6?! {Sembra naturale: sviluppa e attacca e4. Ma il pedone può avanzare. [%cal Rf6e4]} (5... c5?! {Attacca la donna, ma lascia debole la casa d5. [%cal Rc5d4] [%csl Yd5]} 6. Qe3 {La donna si ritira e resta utile. Il cavallo in b1 potrà puntare a d5. [%cal Gb1c3,Gc3d5]})
 6. e5! {Il pedone attacca il cavallo e guadagna spazio. [%cal Re5f6]} Ng8 {Il cavallo torna a casa e il Bianco ha guadagnato due mosse. Il Nero sta meglio con 5...Df6, che propone il cambio delle donne.} *""")],
 ricorda=["Dopo 4.Cxd4 il Bianco ha spazio e linee aperte.", "Se il Nero cambia i cavalli, la tua donna sta bene al centro.", "Se il Nero attacca d4, difendilo con pezzi che si sviluppano."],
 fonti=[("World Chess, Best Chess Openings for Beginners", "https://shop.worldchess.com/blogs/news/chess-openings-for-beginners"), LICHESS]),

dict(id="londra", cat="aperture", titolo="Sistema Londra", lato="w",
 sommario="Per il Bianco con 1.d4. Quasi sempre lo stesso schema, qualunque cosa faccia il Nero.",
 idee=[("Bianco", "Alfiere in f4 prima di giocare e3, poi pedoni in c3 ed e3, cavalli in d2 e f3. Spesso si attacca sul lato di re."),
       ("Nero", "Colpisci il centro con c5, oppure prepara e5. Occhio al pedone b2: l'alfiere uscito da c1 non lo difende più.")],
 esempi=[dict(pgn="""1. d4 d5 {La risposta più frequente.}
 (1... Nf6 {Il Nero sviluppa e aspetta a impegnare i pedoni.} 2. Bf4 {L'alfiere esce lo stesso.} g6 {Il Nero mette l'alfiere in g7, sulla lunga diagonale.} 3. Nf3 {Difende d4 e controlla e5.} Bg7 {L'alfiere guarda tutta la diagonale. [%cal Gg7d4]} 4. e3 {Sostiene d4 e apre la strada all'alfiere in f1.} d6 {Prepara la spinta in e5.} 5. Be2 {Contro questo schieramento l'alfiere sta meglio in e2: da d3 troverebbe davanti il pedone g6.} O-O {Il Bianco arrocca e completa lo schema con c3 e Cbd2.})
 2. Bf4 {La mossa chiave: l'alfiere esce prima di e3, altrimenti resterebbe chiuso. [%cal Gf4c7]}
 Nc6 {Molto comune tra dilettanti, ma il cavallo blocca il pedone c7, che vorrebbe avanzare.}
 (2... Nf6 3. e3 {Sostiene d4 e apre la strada all'altro alfiere. [%cal Ge3d4]} c5 {Il Nero attacca il centro. [%cal Rc5d4]} 4. c3 {La piramide di pedoni: d4 è ben difeso. [%cal Gc3d4,Ge3d4]} Nc6 {Aumenta la pressione su d4. [%cal Rc6d4]} 5. Nd2 {Il cavallo va in d2, non in c3: quella casa serve al pedone.} e6 {Il Nero apre la strada al suo alfiere.} 6. Ngf3 {Terzo difensore di d4 e controllo di e5. [%cal Gf3d4,Gf3e5]} Bd6 {Il Nero offre il cambio degli alfieri.} 7. Bg3 {Il Bianco si ritira e lascia decidere all'avversario.} O-O 8. Bd3 {L'alfiere punta h7: qui nasce l'attacco sul lato di re. [%cal Gd3h7]} b6 {Il Nero prepara la diagonale per l'altro alfiere.} 9. Qe2 {Schema completo. La prossima idea è Ce5. [%cal Gf3e5]} Bb7 {Entrambi hanno finito lo sviluppo. Il Bianco guarda al lato di re, il Nero al centro e al lato di donna.})
 3. e3 {Sostiene d4. [%cal Ge3d4]} Nf6 {Anche il Nero sviluppa.} 4. Nf3 {Stesso schema di sempre: seguiranno c3, Cbd2 e Ad3. [%cal Gf1d3,Gb1d2,Gc2c3]} *""")],
 ricorda=["Prima Af4, poi e3.", "La piramide b2, c3, d4, e3 tiene il centro.", "Contro l'alfiere nero in g7, metti il tuo in e2."],
 fonti=[("Chess.com, London System", C+"openings/London-System"), ("Wikipedia, London System", W+"London_System"), LICHESS]),

dict(id="gambetto-donna", cat="aperture", titolo="Gambetto di Donna", lato="w",
 sommario="Per il Bianco con 1.d4. Offri un pedone laterale per conquistare il centro.",
 idee=[("Bianco", "Usa il pedone c per attaccare d5. Se il Nero lo cattura, lo recuperi e ti resta più centro."),
       ("Nero", "Difendi d5 con e6, oppure accetta il pedone e restituiscilo in cambio di uno sviluppo facile. Non cercare di tenerlo.")],
 esempi=[dict(pgn="""1. d4 d5 2. c4 {Il Bianco attacca d5. Non è un vero sacrificio: il pedone si recupera. [%cal Rc4d5]}
 e6 {Rifiutato: il Nero difende d5, ma chiude il proprio alfiere in c8. [%cal Ge6d5] [%csl Yc8]}
 (2... dxc4 {Accettato.} 3. e3 {L'alfiere in f1 ora attacca c4. [%cal Rf1c4]}
  b5? {Il Nero prova a tenere il pedone. È l'errore più comune.} (3... Nf6 {La strada giusta: sviluppo invece del pedone.} 4. Bxc4 {Pedone recuperato.} e6 {Il Nero apre la strada all'alfiere in f8.} 5. Nf3 {Il Bianco è pronto ad arroccare.} c5 {Il Nero attacca il centro. [%cal Rc5d4]} 6. O-O a6 {Posizione sana per entrambi.})
  4. a4 {Attacca la catena dalla base. [%cal Ra4b5]} c6 {Difende b5, ma indebolisce la grande diagonale.} 5. axb5 cxb5? {Riprendere apre la strada fino alla torre in a8. [%csl Ya8]} 6. Qf3! {La donna attacca la torre in a8 e il Nero perde un pezzo. [%cal Rf3a8]})
 3. Nc3 {Aumenta la pressione su d5. [%cal Rc3d5]} Nf6 {Aggiunge un difensore. [%cal Gf6d5]} 4. cxd5 {La variante di cambio, facile da capire.} exd5 {Così l'alfiere in c8 torna libero.}
 5. Bg5 {Inchioda il cavallo alla donna. [%cal Rg5d8]} c6 {Consolida d5.} 6. e3 {Sostiene d4 e libera l'alfiere.} Be7 {Toglie l'inchiodatura.} 7. Bd3 {L'alfiere prende la diagonale verso h7.} Nbd7 {Sostiene il cavallo in f6. [%cal Gd7f6]} 8. Qc2 {Donna e alfiere guardano insieme h7. [%cal Gc2h7]} O-O 9. Nf3 {Il Bianco può arroccare e scegliere: spingere al centro in e4 o avanzare i pedoni sul lato di donna.} *""")],
 ricorda=["Dopo dxc4 non avere fretta: con e3 recuperi il pedone.", "Se il Nero lo difende con b5, rispondi a4.", "Nella variante di cambio sviluppa con Ag5, e3, Ad3 e Dc2."],
 fonti=[("Wikipedia, Queen's Gambit Declined", W+"Queen%27s_Gambit_Declined"), ("World Chess, Best Chess Openings for Beginners", "https://shop.worldchess.com/blogs/news/chess-openings-for-beginners"), LICHESS]),

dict(id="alapin", cat="aperture", titolo="Contro la Siciliana: variante Alapin", lato="w",
 sommario="Per il Bianco contro 1...c5. Un piano solo e poca teoria.",
 idee=[("Bianco", "Gioca c3 per spingere in d4 e avere due pedoni al centro. Se il Nero cambia in d4, riprendi con il pedone c."),
       ("Nero", "Reagisci subito al centro, prima che il Bianco lo occupi: d5 oppure Cf6.")],
 esempi=[
  dict(titolo="Le più frequenti", pgn="""1. e4 c5 {La Siciliana: il Nero controlla d4 senza copiare il Bianco. [%cal Gc5d4]} 2. c3 {L'Alapin: prepara d4. Se il Nero cambia, il Bianco riprende con il pedone. [%cal Gc3d4]}
   Nc6 {Sviluppa, ma non impedisce il piano del Bianco.}
   (2... e6 {Solida: prepara d5. [%cal Ge6d5]} 3. d4 {Ecco i due pedoni al centro.} d5 {Il Nero li attacca. [%cal Rd5e4]} 4. exd5 {Il Bianco semplifica.} exd5 5. Be3 {Difende d4 e sviluppa. Il gioco è equilibrato e semplice da capire. [%cal Ge3d4]})
   3. d4 {Il centro è conquistato. [%cal Rd4c5]} cxd4 4. cxd4 {Il pedone c riprende: due pedoni affiancati in d4 ed e4.} d5 {La reazione corretta: il Nero attacca il centro prima che avanzi. [%cal Rd5e4]} 5. exd5 Qxd5 {La donna attacca d4. [%cal Rd5d4]} 6. Nf3 {Difende d4 sviluppando. Più avanti il cavallo in c3 attaccherà la donna. [%cal Gf3d4,Gb1c3]} *"""),
  dict(titolo="Le più forti", pgn="""1. e4 c5 2. c3 {Le due reazioni migliori del Nero sono d5 e Cf6: colpiscono subito e4. [%cal Gd7d5,Gg8f6]}
   d5 {Attacca e4. La donna potrà stare al centro, perché il pedone occupa c3 e il cavallo non può scacciarla da lì. [%cal Rd5e4]}
   (2... Nf6 {Attacca e4 con un pezzo. [%cal Rf6e4]} 3. e5 {Guadagna spazio scacciando il cavallo. [%cal Re5f6]} Nd5 {Il cavallo trova una buona casa al centro.} 4. d4 cxd4 5. Nf3 {Prima lo sviluppo: il pedone si riprende dopo. [%cal Rf3d4]} Nc6 6. cxd4 {Il Bianco ha spazio, il Nero una buona casa per il cavallo.} d6 {Il Nero attacca la punta e5. [%cal Rd6e5]})
   3. exd5 Qxd5 4. d4 {Il piano riesce lo stesso.} Nf6 {Sviluppa.} 5. Nf3 {Il Bianco si prepara ad arroccare.} e6 {Il Nero apre la strada all'alfiere in f8. Posizione equilibrata.} *""")],
 ricorda=["Dopo 1...c5 gioca c3 e poi d4.", "Se il Nero cambia in d4, riprendi con il pedone.", "Contro Cf6 spingi in e5."],
 fonti=[("Wikipedia, Sicilian Defence, Alapin Variation", W+"Sicilian_Defence,_Alapin_Variation"), ("Chess.com, Sicilian Defense", C+"openings/Sicilian-Defense"), LICHESS]),

dict(id="due-cavalli", cat="aperture", titolo="Difesa dei due cavalli", lato="b",
 sommario="Per il Nero contro l'Italiana, con la risposta all'attacco in g5.",
 idee=[("Bianco", "Puoi attaccare subito f7 con Cg5, oppure giocare con calma d3."),
       ("Nero", "Contro Cg5 rispondi d5 e poi Ca5: cedi un pedone, ma ottieni sviluppo e iniziativa.")],
 esempi=[dict(pgn="""1. e4 e5 2. Nf3 Nc6 3. Bc4 Nf6 {Il Nero sviluppa e attacca e4. [%cal Rf6e4]}
 4. Ng5 {Due pezzi attaccano f7. Attenzione. [%cal Rg5f7,Rc4f7]}
 (4. d3 {La mossa calma. [%cal Gd3e4]} Bc5 {Il Nero sviluppa l'alfiere e può arroccare. [%cal Gc5f2]} 5. O-O {Il Bianco arrocca.} d6 {Difende e5 e apre la diagonale all'altro alfiere.} 6. c3 {Prepara d4. [%cal Gc3d4]} O-O {Posizione equilibrata, senza pericoli immediati.})
 d5 {Chiude la diagonale dell'alfiere: è la difesa principale. [%cal Gd5c4]} 5. exd5 {Ora il pedone attacca il cavallo in c6. [%cal Rd5c6]}
 Nxd5?! {La ripresa che viene spontanea a metà dei dilettanti. È rischiosa.}
 (5... Na5! {La mossa consigliata: attacca l'alfiere. [%cal Ra5c4]} 6. Bb5+ {L'alfiere si salva con scacco.} c6 {Para lo scacco e apre linee.} 7. dxc6 {Il Bianco prende un pedone.} bxc6 {Il Nero ha un pedone in meno, ma attacca di nuovo l'alfiere. [%cal Rc6b5]} 8. Be2 {L'alfiere si ritira.} h6 {Scaccia anche il cavallo. [%cal Rh6g5]} 9. Nf3 {Il cavallo torna indietro.} e4 {Guadagna altro tempo. [%cal Re4f3]} 10. Ne5 {Il Bianco ha un pedone in più, il Nero più sviluppo e più spazio.})
 6. Nxf7 {Il Fegatello: il cavallo si sacrifica per trascinare fuori il re.} Kxf7 {Il re è costretto a esporsi.} 7. Qf3+ {Scacco e attacco al cavallo in d5. [%cal Rf3f7,Rf3d5]} Ke6 {L'unico modo per difendere il cavallo, ma il re è al centro della scacchiera.} 8. Nc3 {Terzo attaccante su d5. Difendersi dal vivo è molto difficile. [%cal Rc3d5,Rc4d5]} *""")],
 ricorda=["Contro 4.Cg5 la risposta è 4...d5.", "Dopo 5.exd5 gioca 5...Ca5, non 5...Cxd5.", "Un pedone in meno si può accettare, se in cambio sviluppi con minacce."],
 fonti=[("Wikipedia, Two Knights Defense", W+"Two_Knights_Defense"), LICHESS]),

dict(id="caro-kann", cat="aperture", titolo="Difesa Caro-Kann", lato="b",
 sommario="Per il Nero contro 1.e4. Struttura solida e alfiere libero.",
 idee=[("Bianco", "Prendi spazio con e5 oppure cambia in d5 e sviluppa in modo semplice."),
       ("Nero", "Appoggia d5 con c6, porta fuori l'alfiere campochiaro prima di giocare e6, poi attacca il centro con c5.")],
 esempi=[dict(pgn="""1. e4 c6 {Prepara d5: se il Bianco cattura, riprende il pedone c. [%cal Gc6d5]} 2. d4 d5 {Il Nero attacca e4. [%cal Rd5e4]}
 3. e5 {Variante di spinta: il Bianco prende spazio.}
 (3. exd5 {Variante di cambio.} cxd5 {I pedoni sono simmetrici e il Nero respira.}
  4. Nf3 {Sviluppo semplice.} (4. Bd3 {Toglie la casa f5 all'alfiere nero. [%cal Gd3f5]} Nc6 {Attacca d4. [%cal Rc6d4]} 5. c3 {Lo difende.} Nf6 {Sviluppo naturale.} 6. Bf4 {Il Bianco porta fuori l'alfiere e controlla e5.} Bg4 {L'alfiere esce dall'altra parte prima di e6. [%cal Gg4d1]})
  Nc6 {Sviluppo e pressione su d4. Seguono Cf6, Ag4 e poi e6. [%cal Rc6d4,Gc8g4]})
 Bf5 {Il punto forte della Caro-Kann: l'alfiere esce prima di chiudere con e6. [%cal Gf5b1]}
 4. Bd3 {Offre il cambio degli alfieri: molto giocata tra dilettanti.}
 (4. Nf3 {Sviluppo tranquillo, la variante Short.} e6 {Ora si può chiudere: l'alfiere è già fuori.} 5. Be2 {Il Bianco prepara l'arrocco.} c5 {Il Nero attacca la base della catena di pedoni. [%cal Rc5d4]})
 Bxd3 {Il Nero accetta il cambio.} 5. Qxd3 {La donna riprende ed entra in gioco.} e6 {Il Nero ha cambiato l'alfiere che di solito resta passivo. Prossima idea: c5. [%cal Gc6c5]} *""")],
 ricorda=["c6, poi d5, poi l'alfiere in f5 o g4, e solo dopo e6.", "Contro la spinta in e5, attacca d4 con c5.", "Nella variante di cambio il Nero sviluppa senza problemi."],
 fonti=[("Chess.com, Caro-Kann Defense", C+"openings/Caro-Kann-Defense"), ("US Chess Sales, Caro-Kann Defense", "https://www.uscfsales.com/chess-blog/caro-kann-defense-good-for-beginners-and-grandmasters/"), LICHESS]),

dict(id="scandinava", cat="aperture", titolo="Difesa Scandinava", lato="b",
 sommario="Per il Nero contro 1.e4. Poche mosse da ricordare e centro aperto da subito.",
 idee=[("Bianco", "Sviluppa il cavallo in c3 attaccando la donna, poi occupa il centro con d4."),
       ("Nero", "Metti la donna in a5, sviluppa cavallo in f6 e alfiere in f5, poi chiudi con c6 ed e6.")],
 esempi=[dict(pgn="""1. e4 d5 {Il Nero attacca subito e4. [%cal Rd5e4]} 2. exd5 Qxd5 {La donna riprende: esce presto, ma il Nero sa già dove metterla.}
 3. Nc3 {Sviluppa e attacca la donna. [%cal Rc3d5]} Qa5 {La casa principale: attiva e difficile da scacciare. [%cal Ga5e1]}
 4. d4 {Il Bianco occupa il centro.} (4. Nf3 {Prima il cavallo: di solito si arriva alla stessa posizione.} Nf6 {Sviluppa e controlla il centro.} 5. d4 {Il Bianco prende spazio.} Bf5 {L'alfiere esce prima di e6. [%cal Gf5c2]})
 Nf6 {Sviluppa e controlla il centro.} 5. Nf3 {Il Bianco prepara l'arrocco.} Bf5 {La variante classica: l'alfiere è attivo. [%cal Gf5c2]} 6. Bc4 {Il Bianco completa lo sviluppo.} e6 {Ora il Nero può chiudere e preparare l'arrocco.} 7. Bd2 {Prepara una scoperta: spostando il cavallo, l'alfiere attacca la donna in a5. [%cal Rd2a5]} c6 {Apre la ritirata alla donna verso d8 e c7, e rinforza d5. [%cal Ga5d8]} *""")],
 ricorda=["Dopo 3.Cc3 la donna va in a5.", "L'alfiere esce in f5 prima di e6.", "Gioca c6 per dare una via di fuga alla donna."],
 fonti=[("365Chess, Best Chess Openings for Beginners", "https://365chess.com/view/best-chess-openings-for-beginners/"), LICHESS]),

dict(id="siciliana", cat="aperture", titolo="Difesa Siciliana, variante del Dragone", lato="b",
 sommario="Per il Nero contro 1.e4, se cerchi gioco attivo. Più impegnativa delle altre difese.",
 idee=[("Bianco", "Apri il centro con d4 e sfrutta il vantaggio di sviluppo. Spesso si attacca sul lato di re."),
       ("Nero", "Cambia il pedone c con il pedone d, metti l'alfiere in g7 e usa la colonna c per il contrattacco.")],
 esempi=[dict(pgn="""1. e4 c5 {Il Nero controlla d4 con un pedone laterale e rompe la simmetria. [%cal Gc5d4]}
 2. Nf3 {La mossa più giocata: prepara d4. [%cal Gd2d4]}
 (2. Bc4 {Molto comune tra dilettanti: l'alfiere guarda f7. [%cal Gc4f7]} e6 {Chiude la diagonale e prepara d5. [%cal Ge6d5]} 3. Nf3 d5 {Il Nero attacca l'alfiere e conquista il centro guadagnando tempo. [%cal Rd5c4]})
 d6 {Controlla e5 e apre la diagonale dell'alfiere in c8.} 3. d4 cxd4 {Lo scambio tipico: un pedone laterale per uno centrale.} 4. Nxd4 {Il Bianco ha più spazio, il Nero la colonna c semiaperta. [%cal Gc8c1]} Nf6 {Attacca e4. [%cal Rf6e4]} 5. Nc3 {Lo difende. [%cal Gc3e4]}
 g6 {Il Dragone: l'alfiere andrà in g7. [%cal Gf8g7]}
 6. Be3 {Prepara Dd2 e spesso l'arrocco lungo.}
 (6. Be2 {La via tranquilla.} Bg7 7. Be3 Nc6 {Preme su d4. [%cal Rc6d4]} 8. O-O O-O 9. Nb3 {Il cavallo evita il cambio. Entrambi hanno il re al sicuro e il gioco è equilibrato.})
 Bg7 {L'alfiere controlla la lunga diagonale. [%cal Gg7d4]}
 (6... Ng4?? {Attacca l'alfiere, ma è una trappola. [%cal Rg4e3]} 7. Bb5+ {Il Nero perde materiale: se interpone l'alfiere in d7, quel pezzo resta inchiodato e la donna bianca cattura in g4. [%cal Rb5e8,Rd1g4]})
 7. f3 {Difende e4 e toglie g4 al cavallo. [%cal Gf3e4,Gf3g4]} O-O 8. Qd2 {Con Ah6 il Bianco vorrà cambiare l'alfiere in g7. [%cal Gd2h6]} Nc6 {Sviluppo e pressione su d4. [%cal Rc6d4]} 9. O-O-O {Arrocchi opposti: ora ognuno attacca il re dell'altro, e conta arrivare primi.} d5 {La spinta centrale: chi è attaccato su un lato risponde al centro. [%cal Rd5e4]} *""")],
 ricorda=["c5, d6, scambio in d4, Cf6, g6, Ag7, arrocco.", "Non giocare 6...Cg4: c'è lo scacco in b5.", "Contro 2.Ac4 rispondi e6 e poi d5."],
 fonti=[("Wikipedia, Sicilian Defence", W+"Sicilian_Defence"), ("Wikipedia, Dragon Variation", W+"Sicilian_Defence,_Dragon_Variation"), ("Chess.com, Sicilian Defense", C+"openings/Sicilian-Defense"), LICHESS]),

dict(id="donna-rifiutato", cat="aperture", titolo="Gambetto di Donna rifiutato", lato="b",
 sommario="Per il Nero contro 1.d4. Una delle difese più solide in assoluto.",
 idee=[("Bianco", "Sfrutta lo spazio in più e l'alfiere nero passivo in c8."),
       ("Nero", "Tieni d5, arrocca, poi libera il gioco con c5 o cambiando in c4 al momento giusto.")],
 esempi=[dict(pgn="""1. d4 d5 2. c4 e6 {Il Nero difende d5 e apre la strada all'alfiere in f8. [%cal Ge6d5]} 3. Nc3 Nf6 {Sviluppo e secondo difensore di d5. [%cal Gf6d5]}
 4. Bg5 {Inchioda il cavallo alla donna. [%cal Rg5d8]}
 (4. Nf3 {Sviluppo naturale.} Be7 {Prepara l'arrocco.} 5. Bf4 {L'alfiere esce prima di e3.} O-O {Prima il re al sicuro.} 6. e3 {Il Bianco completa il centro.} c5 {La spinta liberatoria: il Nero attacca il centro. [%cal Rc5d4]} 7. dxc5 {Il Bianco cambia.} Bxc5 {L'alfiere si attiva e il Nero gioca libero.})
 Be7 {Toglie l'inchiodatura: ora il cavallo può muoversi.} 5. e3 {Sostiene d4 e libera l'alfiere in f1.} O-O {Il re è al sicuro dopo cinque mosse.} 6. Nf3 {Sviluppo naturale.} Nbd7 {Il cavallo sostiene l'altro e prepara c5. [%cal Gd7f6,Gd7c5]} 7. Rc1 {La torre si mette sulla colonna che potrebbe aprirsi. [%cal Gc1c7]} c6 {Rinforza d5.}
 8. Bd3 {L'alfiere ha mosso una volta: è il momento giusto per catturare in c4.} dxc4 {Così il Bianco deve muoverlo ancora e il Nero guadagna un tempo.} 9. Bxc4 {Il Bianco riprende, ma l'alfiere ha mosso due volte.} Nd5 {Propone cambi: chi ha meno spazio respira meglio con meno pezzi. [%cal Rd5c3]} *""")],
 ricorda=["Ordine facile: d5, e6, Cf6, Ae7, arrocco.", "Cattura in c4 solo dopo che il Bianco ha giocato Ad3.", "La spinta in c5 libera i tuoi pezzi."],
 fonti=[("Wikipedia, Queen's Gambit Declined", W+"Queen%27s_Gambit_Declined"), ("World Chess, Best Chess Openings for Beginners", "https://shop.worldchess.com/blogs/news/chess-openings-for-beginners"), LICHESS]),

# ───────────────────────────── MEDIOGIOCO ─────────────────────────────
dict(id="partita-opera", cat="mediogioco", titolo="Dallo sviluppo all'attacco: la partita dell'Opera", lato="w",
 sommario="Morphy, Parigi 1858: diciassette mosse per capire cosa fare finita l'apertura.",
 idee=[("Chi attacca", "Se il re avversario è rimasto al centro, apri linee e porta tutti i pezzi. Un vantaggio di sviluppo dura poco: usalo subito."),
       ("Chi si difende", "Arrocca e completa lo sviluppo. Dopo ogni mossa avversaria chiediti se minaccia matto o materiale.")],
 esempi=[dict(pgn="""1. e4 e5 2. Nf3 d6 3. d4 {Attacca e5 una seconda volta. [%cal Rd4e5,Rf3e5]} Bg4 {Inchioda il cavallo, ma il Nero dovrà cedere l'alfiere.} 4. dxe5 Bxf3 {Se il Nero riprendesse subito in e5, perderebbe un pedone.} 5. Qxf3 {La donna riprende: l'alfiere nero, che si era sviluppato, non c'è più.} dxe5 {Materiale pari, ma il Bianco ha già la donna attiva e la coppia degli alfieri.}
 6. Bc4 {Minaccia matto in f7. [%cal Rf3f7,Rc4f7]} Nf6? {Para il matto, ma permette un secondo attacco.} 7. Qb3! {Doppio attacco: f7 e b7. [%cal Rb3f7,Rb3b7]} Qe7 {Difende f7, ma blocca l'alfiere in f8.} 8. Nc3 {Morphy lascia perdere il pedone b7 e continua a sviluppare.} c6 {Difende b7, perché ora la donna nera guarda lungo la settima traversa. [%cal Ge7b7]}
 9. Bg5 {Inchioda il cavallo. Il Bianco ha quattro pezzi in gioco, il Nero due. [%cal Rg5e7]} b5? {Il Nero scaccia l'alfiere, ma il suo re è ancora al centro.} 10. Nxb5! {Sacrificio per aprire le linee verso il re.} cxb5 {Il Nero accetta.} 11. Bxb5+ {Due pedoni per il cavallo e tutte le linee aperte. [%cal Rb5e8]} Nbd7 {Ora è inchiodato anche questo cavallo. [%cal Rb5e8]}
 12. O-O-O {Arrocco e torre sulla colonna aperta in una sola mossa. [%cal Rd1d7]} Rd8 {Difende ancora il cavallo in d7. [%cal Gd8d7]} 13. Rxd7! {Elimina il difensore.} Rxd7 {Adesso è la torre a essere inchiodata. [%cal Rb5e8]} 14. Rd1 {Arriva l'ultimo pezzo: tutto il Bianco partecipa all'attacco. [%cal Rd1d7,Rb5d7]} Qe6 {Propone il cambio delle donne e libera il cavallo in f6, ma è tardi.}
 15. Bxd7+ {L'alfiere si cambia per liberare la colonna d.} Nxd7? {Il cavallo riprende, ma ora si può deviare da d7. [%cal Gb3b8]} 16. Qb8+!! {Sacrificio di donna: il cavallo è costretto a catturare e lascia d8. [%cal Rb8e8]} Nxb8 17. Rd8# {Matto con torre e alfiere. I pezzi neri in f8 e h8 non si sono mai mossi. [%cal Rd8e8,Gg5d8]} *""")],
 ricorda=["Finita l'apertura, scegli un piano: non spostare pezzi avanti e indietro.", "Contro un re al centro, apri le linee.", "Porta all'attacco tutti i pezzi, soprattutto le torri.", "Se sei in vantaggio di materiale cambia i pezzi; se sei in svantaggio evitalo."],
 fonti=[("Chess.com, The Middlegame: What to Do", C+"article/view/the-middlegame---what-to-do"), PGNMENTOR]),

dict(id="forchetta", cat="mediogioco", titolo="La forchetta", lato="b",
 sommario="Un solo pezzo attacca due bersagli. L'avversario può salvarne uno.",
 idee=[("Chi attacca", "Cerca case da cui un cavallo o un pedone colpisce due pezzi. Se uno dei due è il re, la risposta è obbligata."),
       ("Chi si difende", "Non lasciare due pezzi importanti a distanza di cavallo e controlla le case avanzate dei pedoni.")],
 esempi=[
  dict(titolo="Di pedone", lato="b", pgn="""1. e4 e5 2. Nf3 Nc6 3. Bc4 Nf6 4. Nc3 {Sviluppo naturale, ma permette un piccolo trucco.} Nxe4 {Il Nero dà un cavallo per un pedone. Solo per una mossa.} 5. Nxe4 d5 {Forchetta: il pedone attacca alfiere e cavallo. Uno dei due cadrà. [%cal Rd5c4,Rd5e4]} 6. Bd3 dxe4 {Pezzo recuperato.} 7. Bxe4 {Materiale pari, ma il Nero ha più libertà al centro.} *"""),
  dict(titolo="Di cavallo", lato="b", sotto="Tissir - Dreev, Mondiale FIDE 2004", fen="r5k1/1p1q1pbp/6p1/2Pp4/p3nQ2/P4P2/B2B2PP/2R4K b - - 2 33",
   pgn="""33... Nf2+ {Scacco: il re deve muovere e il cavallo riparte con guadagno di tempo. [%cal Rf2h1]} 34. Kg1 Nd3 {Forchetta su donna e torre. Il Bianco abbandonò. [%cal Rd3f4,Rd3c1]} *"""),
  dict(titolo="In f7", lato="w", pgn="""1. e4 e5 2. Nf3 Nc6 3. Bc4 Nf6 4. Ng5 {Cavallo e alfiere attaccano f7. [%cal Rg5f7,Rc4f7]} h6? {Scaccia il cavallo, ma non difende f7.} 5. Nxf7 {Forchetta su donna e torre. Il re non può catturare: l'alfiere protegge il cavallo. [%cal Rf7d8,Rf7h8]} *""")],
 ricorda=["Una forchetta con scacco è la più forte.", "Il cavallo è il pezzo ideale: chi viene attaccato di solito non può rispondere all'attacco.", "Prima di muovere, controlla se un cavallo può saltare tra due tuoi pezzi."],
 fonti=[("Wikipedia, Fork", W+"Fork_(chess)"), PGNMENTOR, LICHESS]),

dict(id="inchiodatura", cat="mediogioco", titolo="L'inchiodatura", lato="w",
 sommario="Un pezzo non può muoversi perché dietro ne ha uno più importante.",
 idee=[("Chi attacca", "Usa alfieri, torri e donna. Un pezzo inchiodato difende male: attaccalo di nuovo."),
       ("Chi si difende", "Interponi un pezzo, sposta quello che sta dietro o scaccia chi inchioda. Se dietro non c'è il re, controlla se puoi muovere lo stesso.")],
 esempi=[
  dict(titolo="Assoluta", lato="w", pgn="""1. e4 e5 2. Nf3 Nc6 3. Bb5 d6 {Muovendo questo pedone il Nero inchioda il proprio cavallo: dietro c'è il re, quindi muoverlo è illegale. [%cal Rb5e8]} 4. d4 {Il Bianco ne approfitta: attacca e5, che il cavallo inchiodato non può più difendere. [%cal Rd4e5,Rf3e5]} Bd7 {Il Nero interpone l'alfiere. L'inchiodatura è finita e il cavallo può muoversi. [%cal Gd7c6]} *"""),
  dict(titolo="Relativa", lato="b", sotto="La trappola dell'elefante", pgn="""1. d4 d5 2. c4 e6 3. Nc3 Nf6 4. Bg5 {Il cavallo è inchiodato alla donna. Può muoversi, ma sembra costare la donna. [%cal Rg5d8]} Nbd7 {Una trappola: il Nero finge di lasciare d5 indifeso.} 5. cxd5 exd5
   6. Nxd5? {Il Bianco conta sull'inchiodatura e prende un pedone. È un errore.} Nxd5! {Il cavallo si muove lo stesso.} 7. Bxd8 Bb4+ {Il punto: scacco, e l'unica difesa è interporre la donna. [%cal Rb4e1]} 8. Qd2 Bxd2+ 9. Kxd2 Kxd8 {Il Nero ha recuperato la donna e ha un cavallo in più.} *""")],
 ricorda=["Assoluta: dietro c'è il re, il pezzo non può lasciare la linea.", "Relativa: il pezzo può muoversi, quindi calcola prima di fidarti.", "Un pezzo inchiodato è un cattivo difensore."],
 fonti=[("Wikipedia, Pin", W+"Pin_(chess)"), ("Wikipedia, Elephant Trap", W+"Elephant_Trap"), LICHESS]),

dict(id="infilata", cat="mediogioco", titolo="L'infilata", lato="w",
 sommario="Il contrario dell'inchiodatura: il pezzo più importante sta davanti e deve scansarsi.",
 idee=[("Chi attacca", "Cerca re e donna, o re e torre, sulla stessa linea. Uno scacco li infila."),
       ("Chi si difende", "Non mettere il re in linea con un tuo pezzo indifeso, soprattutto nei finali.")],
 esempi=[
  dict(titolo="Di alfiere e donna", lato="w", sotto="Short - Vaganian, Barcellona 1989", fen="2Q5/1p4q1/p4k2/6p1/P3b3/6BP/5PP1/6K1 w - - 4 51",
   pgn="""51. Be5+! {L'alfiere infila re e donna. Il Nero abbandonò qui. [%cal Re5f6,Re5g7]} Kxe5 {Se il re cattura l'alfiere, arriva una seconda infilata.} 52. Qc3+ {Di nuovo re e donna sulla stessa diagonale. [%cal Rc3e5,Rc3g7]} Kd5 53. Qxg7 {Il Bianco ha dato un alfiere e ha vinto la donna.} *"""),
  dict(titolo="Di torre", lato="b", sotto="Schema classico dei finali", fen="8/R7/6k1/8/8/8/p4K2/r7 b - - 0 1",
   pgn="""1... Rh1! {La torre lascia il pedone, ma minaccia di promuoverlo. [%cal Ga2a1]} 2. Rxa2 Rh2+ {Infilata: il re deve spostarsi e la torre in a2 cade. [%cal Rh2f2,Rh2a2]} 3. Kg3 Rxa2 {Il Nero ha vinto una torre.} *""")],
 ricorda=["Inchiodatura: il pezzo debole sta davanti. Infilata: sta davanti quello forte.", "Alfieri, torri e donna sono gli unici pezzi che possono infilare.", "Nei finali di torre fai attenzione al re sulla settima o sulla seconda traversa."],
 fonti=[("Wikipedia, Skewer", W+"Skewer_(chess)"), PGNMENTOR]),

dict(id="scoperta", cat="mediogioco", titolo="L'attacco di scoperta", lato="w",
 sommario="Sposti un pezzo e liberi l'attacco di quello che sta dietro: due minacce in una mossa.",
 idee=[("Chi attacca", "Trova un tuo pezzo che copre la linea di un altro. Muovilo creando una seconda minaccia, meglio se con scacco."),
       ("Chi si difende", "Quando la tua donna è sulla stessa linea di una torre o di una donna avversaria, spostala anche se in mezzo c'è un pezzo.")],
 esempi=[
  dict(titolo="Trappola francese", lato="w", pgn="""1. e4 e6 2. d4 d5 3. e5 c5 4. c3 Nc6 5. Nf3 Qb6 {Il Nero preme su d4. [%cal Rb6d4,Rc6d4,Rc5d4]} 6. Bd3 {Sembra lasciare d4 senza difesa sufficiente.} cxd4 7. cxd4 Nxd4? {Il Nero cade nella trappola. Prima serviva Ad7.} 8. Nxd4 Qxd4 9. Bb5+ {Scoperta: l'alfiere dà scacco e apre la colonna alla donna in d1. Il Nero deve parare lo scacco e perde la donna. [%cal Rb5e8,Rd1d4]} Bd7 10. Qxd4 {Donna vinta.} *"""),
  dict(titolo="Scacco di scoperta", lato="w", pgn="""1. e4 e5 2. Nf3 Nf6 3. Nxe5 Nxe4 {Il Nero copia le mosse. Prima era meglio d6. [%csl Ye4]} 4. Qe2 {Attacca il cavallo in e4. [%cal Re2e4]}
   Nf6?? {Scappa, ma apre la colonna e.} (4... Qe7 {La difesa giusta: il Nero contrattacca in e5. [%cal Re7e5]} 5. Qxe4 d6 {Il cavallo in e5 è inchiodato alla donna: il Nero recupera il pezzo e resta con un pedone in meno. [%cal Rd6e5]})
   5. Nc6+ {Scacco di scoperta: dà scacco la donna, mentre il cavallo attacca la donna nera. [%cal Re2e8,Rc6d8]} Be7 6. Nxd8 {Il Nero ha potuto parare solo lo scacco.} *""")],
 ricorda=["Il pezzo che si muove è libero di fare danni: scegli la casa peggiore per l'avversario.", "Nello scacco doppio attaccano due pezzi insieme: solo il re può rispondere, muovendosi.", "Copiare le mosse dell'avversario non è una difesa."],
 fonti=[("Wikipedia, Discovered attack", W+"Discovered_attack"), LICHESS]),

dict(id="difensore", cat="mediogioco", titolo="Eliminare il difensore", lato="w",
 sommario="Se un pezzo è difeso una volta sola, cattura chi lo difende.",
 idee=[("Chi attacca", "Per ogni pezzo avversario chiediti chi lo difende. Se il difensore si può catturare o scacciare, il pezzo cade."),
       ("Chi si difende", "Non affidare un pezzo a un solo difensore che può essere cambiato.")],
 esempi=[dict(sotto="Kramnik - Topalov, Linares 2004", fen="8/4kp2/1r1p2p1/1p2p1bp/n7/R4P2/PP2B1PP/1K5R w - - 0 28",
   pgn="""28. Bxb5! {Il cavallo in a4 è difeso solo dal pedone b5. Kramnik elimina il pedone. [%csl Ra4] [%cal Gb5a4]}
   Rxb5 {Il Nero riprende l'alfiere.} (28... Nxb2 {Il Nero dà il cavallo prima di perderlo, sperando di riprendere in b5.} 29. Rb3 {Più forte che catturare subito: la torre difende l'alfiere e attacca il cavallo. [%cal Rb3b2,Gb3b5]} Rxb5 30. Rxb5 {Il Bianco ha guadagnato la qualità, cioè una torre per un pezzo leggero.})
   29. Rxa4 {Senza il suo difensore il cavallo cade. Pezzo per pezzo, ma il Bianco guadagna un pedone e conserva la torre che aveva in più contro un alfiere. [%cal Ga3a4]} *""")],
 ricorda=["Conta attaccanti e difensori prima di ogni cattura.", "Un cambio apparentemente alla pari può togliere una difesa.", "Se il tuo pezzo è perduto, controlla se può prendere qualcosa prima di cadere."],
 fonti=[("Wikipedia, Undermining", W+"Undermining_(chess)"), PGNMENTOR]),

dict(id="corridoio", cat="mediogioco", titolo="Il matto del corridoio", lato="b",
 sommario="Il re arroccato resta chiuso dai suoi stessi pedoni. Basta una torre.",
 idee=[("Chi attacca", "Quando l'ultima traversa è difesa da un solo pezzo, prova a deviarlo o a cambiarlo."),
       ("Chi si difende", "Tieni una torre o la donna in prima traversa, oppure apri una finestra con h3 (h6 per il Nero).")],
 esempi=[dict(sotto="Bernstein - Capablanca, Mosca 1914", fen="3r2k1/p4ppp/1q6/1Nrn4/8/2p1P3/P1R1QPPP/2R3K1 w - - 8 27",
   pgn="""27. Nxc3? {Il Bianco vince un pedone e sembra tutto difeso. Ma il suo re non ha finestre. [%csl Yg1,Yf2,Yg2,Yh2]} Nxc3 28. Rxc3 Rxc3 29. Rxc3
   Qb2!! {Una delle mosse più famose della storia: la donna si offre e attacca la torre e la donna. Bernstein abbandonò. [%cal Rb2c3,Rb2e2]}
   30. Qxb2 (30. Qe1 {Difende la prima traversa e la torre.} Qxc3 {Ma la torre cade lo stesso: se la donna riprende, arriva il matto in d1. [%cal Rc3e1,Gd8d1]})
   Rd1# {Matto del corridoio: la donna ha lasciato la prima traversa e il re è chiuso dai suoi pedoni. [%cal Rd1g1]} *""")],
 ricorda=["Prima di catturare con la donna o la torre, controlla la tua prima traversa.", "Una finestra costa una mossa e può salvare la partita.", "Un pezzo che difende due cose spesso non riesce a difenderne nessuna."],
 fonti=[("Wikipedia, Back-rank checkmate", W+"Back-rank_checkmate"), PGNMENTOR]),

# ───────────────────────────── FINALI ─────────────────────────────
dict(id="due-torri", cat="finali", titolo="Matto con due torri", lato="w",
 sommario="La scala: una torre chiude, l'altra dà scacco. Il re non serve.",
 idee=[("Chi attacca", "Spingi il re verso il bordo una traversa alla volta. Se si avvicina a una torre, portala dall'altra parte."),
       ("Chi si difende", "Avvicinati alle torri per costringerle a spostarsi: è l'unica resistenza possibile.")],
 esempi=[dict(sotto="Posizione di esempio", fen="8/8/8/4k3/R7/1R6/8/6K1 w - - 0 1",
   pgn="""1. Rb5+ {La torre in a4 chiude la quarta traversa, quella in b5 dà scacco: il re può solo salire. [%cal Ga4h4,Rb5e5]} Kd6 2. Ra6+ {Le torri si alternano, come i piedi su una scala. [%cal Ra6d6,Gb5h5]} Kc7 {Il re si avvicina e minaccia di disturbare.} 3. Rh5 {Prima di continuare, porta la torre lontano. [%cal Gb5h5]} Kb7 {Attacca la torre in a6. [%cal Rb7a6]} 4. Rg6 {Anche questa va lontano. La sesta traversa resta chiusa. [%cal Gg6a6]} Kc7 5. Rh7+ {Riprende la scala. [%cal Rh7c7]} Kd8 6. Rg8# {Matto: una torre controlla la settima, l'altra l'ottava. [%cal Gh7a7,Rg8d8]} *""")],
 ricorda=["Le torri lavorano su due traverse vicine.", "Se il re le attacca, spostale lungo la stessa traversa, il più lontano possibile.", "Funziona anche con donna e torre."],
 fonti=[("Wikipedia, Checkmate", W+"Checkmate"), ("Lichess, Piece Checkmates I", "https://lichess.org/practice")]),

dict(id="matto-donna", cat="finali", titolo="Matto con la donna", lato="w",
 sommario="Restringi lo spazio del re, avvicina il tuo e attento allo stallo.",
 idee=[("Chi attacca", "La donna chiude il re in un rettangolo sempre più piccolo. Da sola non dà matto: serve il tuo re."),
       ("Chi si difende", "Resta al centro finché puoi e cerca lo stallo: se non hai mosse legali e non sei sotto scacco, è patta.")],
 esempi=[dict(fen="8/8/8/8/4k3/8/5Q2/1K6 w - - 0 1",
   pgn="""1. Qf6 {La donna taglia la scacchiera: il re nero resta chiuso in un rettangolo. [%cal Gf6a6,Gf6f1]} Kd5 2. Qe7 {Il rettangolo si restringe. [%cal Ge7e1,Ge7a7]} Kd4 3. Kc2 {La donna ha fatto il suo lavoro, ora si avvicina il re.} Kd5 {Il Nero resta al centro finché può.} 4. Kc3 Kc6 5. Kc4 {Il re bianco guadagna terreno passo dopo passo.} Kb6 6. Qd7 {Ancora meno spazio: restano le colonne a e b. [%cal Gd7a7,Gd7d1]} Ka6 7. Qb5+ {Lo spinge sul bordo.} Ka7 8. Kc5 {Di nuovo il re si avvicina.} Ka8 {Attenzione: nell'angolo il rischio di stallo è alto. [%csl Ya8]}
   9. Kc6 {La mossa giusta: il re si avvicina e il Nero ha ancora una casa.} (9. Qb6?? {Un errore che capita spesso: il Nero non è sotto scacco ma non può muovere. È stallo, quindi patta. [%csl Ra7,Rb7,Rb8]})
   9... Ka7 10. Qb7# {Matto: la donna è protetta dal re. [%cal Gc6b7]} *""")],
 ricorda=["Donna per chiudere, re per aiutare.", "Quando il re avversario è nell'angolo, controlla sempre che abbia una mossa.", "Con gioco corretto bastano dieci mosse."],
 fonti=[("Wikipedia, Checkmate", W+"Checkmate"), ("Lichess, Piece Checkmates I", "https://lichess.org/practice")]),

dict(id="matto-torre", cat="finali", titolo="Matto con la torre", lato="w",
 sommario="Re e torre insieme: opposizione e taglio.",
 idee=[("Chi attacca", "La torre taglia una colonna o una traversa. Il re va di fronte a quello avversario, poi la torre dà scacco."),
       ("Chi si difende", "Stai lontano dai bordi e attacca la torre appena resta senza difesa.")],
 esempi=[
  dict(titolo="Con l'opposizione", fen="8/8/6k1/8/8/8/8/5RK1 w - - 0 1",
   pgn="""1. Kg2 {La torre in f1 chiude già la colonna f. Lavora solo il re. [%cal Gf1f8]} Kg7 2. Kg3 Kg6 3. Kg4 {Di fronte, con una casa in mezzo: è l'opposizione. Il Nero deve cedere. [%csl Yg5]}
   Kh6 4. Kf5 {Il re avanza di lato.} Kg7 (4... Kh5 {Il Nero si mette sul bordo, di fronte al re.} 5. Rh1# {Matto immediato. [%cal Rh1h5]})
   5. Kg5 Kh7 6. Kf6 Kg8 7. Kg6 {Il re toglie tutta la settima traversa. [%cal Gg6f7,Gg6g7,Gg6h7]} Kh8 8. Rf8# {Matto. La torre ha mosso una volta sola. [%cal Rf8h8]} *"""),
  dict(titolo="Dal centro", fen="8/8/8/4k3/8/4K3/8/4R3 w - - 0 1",
   pgn="""1. Kd3+ Kd5 2. Re4 {La torre chiude il re in un rettangolo, protetta dal suo re. [%cal Ge4e8,Ge4a4]} Kd6 3. Kc4 Kc6 4. Re6+ {Opposizione e scacco: il re deve arretrare. [%cal Re6c6]} Kc7 5. Kc5 Kd7 6. Kd5 {Difende la torre.} Kc7 7. Rd6 {Il rettangolo si restringe. [%cal Gd6d8,Gd6a6]} Kb7 8. Rc6 Ka7 9. Kc5 Kb7 10. Kb5 Ka7 11. Rb6 {Il re è chiuso nella colonna a. [%cal Gb6b8]} Ka8 12. Kc6 Ka7 13. Kc7 {Di lato, a distanza di cavallo: il Nero ha una sola mossa.} Ka8 14. Ra6# {Matto sul bordo. [%cal Ra6a8]} *""")],
 ricorda=["Opposizione, poi scacco: il re perde una traversa.", "Se tocca a te e non sei in opposizione, fai una mossa d'attesa con la torre.", "Con gioco corretto servono al massimo sedici mosse."],
 fonti=[("Wikipedia, Checkmate", W+"Checkmate"), ("Wikipedia, Opposition", W+"Opposition_(chess)")]),

dict(id="quadrato", cat="finali", titolo="La regola del quadrato", lato="b",
 sommario="Capisci a colpo d'occhio se il re raggiunge il pedone, senza contare le mosse.",
 idee=[("Chi attacca", "Se il re avversario è fuori dal quadrato, spingi il pedone e basta."),
       ("Chi si difende", "Entra nel quadrato con la prima mossa possibile. In diagonale ti avvicini più in fretta.")],
 esempi=[
  dict(titolo="Muove il Nero", fen="K7/8/8/8/5P2/k7/8/8 b - - 0 1",
   pgn="""1... Kb4 {Il quadrato va da f4 a f8 e fino alla colonna b. Il re ci entra, quindi arriva in tempo. [%cal Yf4f8,Yf8b8,Yb8b4,Yb4f4]} 2. f5 Kc5 {A ogni spinta il quadrato si restringe, ma il re resta dentro. [%cal Yf5f8,Yf8c8,Yc8c5,Yc5f5]} 3. f6 Kd6 4. f7 Ke7 5. f8=Q+ Kxf8 {Preso in tempo: patta.} *"""),
  dict(titolo="Muove il Bianco", lato="w", fen="K7/8/8/8/5P2/k7/8/8 w - - 0 1",
   pgn="""1. f5 {Il quadrato ora va dalla colonna c alla f. Il re è fuori. [%cal Yf5f8,Yf8c8,Yc8c5,Yc5f5]} Kb4 {Ci si avvicina, ma è una mossa in ritardo.} 2. f6 Kc5 3. f7 Kd6 4. f8=Q+ {Promozione: il Bianco vince.} *""")],
 ricorda=["Dal pedone alla promozione disegna un quadrato verso il re avversario.", "Re dentro: patta. Re fuori: il pedone passa.", "Dalla casa iniziale il pedone può fare due passi: calcola come se fosse una casa più avanti."],
 fonti=[("Wikipedia, King and pawn versus king endgame", W+"King_and_pawn_versus_king_endgame")]),

dict(id="opposizione", cat="finali", titolo="L'opposizione", lato="w",
 sommario="I due re di fronte, una casa in mezzo: chi deve muovere perde terreno.",
 idee=[("Chi attacca", "Porta il re davanti al pedone e lascia il tratto all'avversario."),
       ("Chi si difende", "Prendi tu l'opposizione. A volte significa arretrare nella casa giusta, non avanzare.")],
 esempi=[
  dict(titolo="Muove il Nero", fen="8/4k3/8/4K3/4P3/8/8/8 b - - 0 1",
   pgn="""1... Kd7 {I re sono in opposizione e tocca al Nero: deve cedere il passo. [%csl Ye6]} (1... Kf7 {Dall'altra parte è uguale.} 2. Kd6 {Il Bianco passa dal lato libero.} Kf6 3. e5+ Kf7 4. Kd7 {Il re controlla la strada del pedone. [%cal Gd7e8,Gd7e7,Gd7e6]})
   2. Kf6 {Il Bianco avanza dal lato opposto.} Ke8 3. Ke6 {Di nuovo opposizione, e il re è davanti al pedone. [%csl Ye7]} Kd8 4. Kf7 {Controlla e6, e7 ed e8: la strada è libera. [%cal Gf7e6,Gf7e7,Gf7e8]} Kd7 5. e5 Kd8 6. e6 Kc7 7. e7 Kd7 8. e8=Q+ {Promozione.} *"""),
  dict(titolo="Muove il Bianco", lato="b", fen="8/4k3/8/4K3/4P3/8/8/8 w - - 0 1",
   pgn="""1. Kd5 {Stessa posizione, ma tocca al Bianco: è lui a cedere.} Kd7 {Il Nero riprende subito l'opposizione. [%csl Yd6]} 2. e5 Ke7 3. e6 Ke8 {Sempre indietro in linea retta, sulla colonna del pedone.} 4. Kd6 Kd8 {Opposizione. [%csl Yd7]} 5. e7+ Ke8 6. Ke6 {Stallo: patta. Se il re va altrove, il pedone cade.} *"""),
  dict(titolo="Fischer si salva", lato="b", sotto="Gligorić - Fischer, Candidati 1959", fen="2k5/8/8/8/1PK5/8/8/8 b - - 1 57",
   pgn="""57... Kb8! {L'unica mossa che patta. Arretrando, Fischer è pronto a rispondere con l'opposizione a qualsiasi avanzata. La partita finì qui.} (57... Kb7? {Naturale, ma perde.} 58. Kb5 {Ora l'opposizione è del Bianco e il Nero deve cedere. [%csl Yb6]})
   58. Kc5 Kc7 {Opposizione. [%csl Yc6]} 59. Kb5 Kb7 {Ancora. [%csl Yb6]} 60. Ka5 Ka7 {E ancora: il Bianco non passa. [%csl Ya6]} *""")],
 ricorda=["Ha l'opposizione chi NON deve muovere.", "Chi attacca tiene il re davanti al pedone.", "Chi si difende arretra in linea retta e poi si mette di fronte."],
 fonti=[("Wikipedia, Opposition", W+"Opposition_(chess)"), PGNMENTOR]),

dict(id="re-pedone", cat="finali", titolo="Re e pedone contro re", lato="w",
 sommario="Il finale più importante di tutti: quando si vince e quando è patta.",
 idee=[("Chi attacca", "Vinci se hai almeno due di queste tre cose: re davanti al pedone, opposizione, re in sesta traversa."),
       ("Chi si difende", "Occupa la casa davanti al pedone. Contro un pedone di torre basta arrivare nell'angolo.")],
 esempi=[
  dict(titolo="Si vince", fen="3k4/8/3KP3/8/8/8/8/8 b - - 0 1",
   pgn="""1... Ke8 {Il Bianco ha il re in sesta e l'opposizione: due condizioni su tre.} 2. e7 {Il pedone arriva in settima senza scacco: è il segnale che si vince.} Kf7 3. Kd7 {Il re accompagna il pedone. [%cal Gd7e8]} Kf6 4. e8=Q {Promozione.} *"""),
  dict(titolo="È patta", lato="b", fen="3k4/8/3KP3/8/8/8/8/8 w - - 0 1",
   pgn="""1. e7+ {Stessa posizione, ma tocca al Bianco. Il pedone arriva in settima con scacco: di solito è patta.} Ke8 2. Ke6 {Stallo. Ogni altra mossa di re perde il pedone. [%csl Rd8,Rf8,Rd7,Rf7]} *"""),
  dict(titolo="Pedone di torre", lato="b", fen="k7/8/1K6/P7/8/8/8/8 w - - 0 1",
   pgn="""1. a6 {Con il pedone sulla colonna a o h le regole cambiano: il re nell'angolo non si può scacciare.} Kb8 {Il Nero va avanti e indietro tra a8 e b8. [%cal Ga8b8,Gb8a8]} 2. a7+ Ka8 3. Ka6 {Stallo: patta.} *""")],
 ricorda=["Re davanti al pedone, non dietro.", "In settima senza scacco si vince, con scacco di solito è patta.", "Pedone di torre e re nell'angolo: patta."],
 fonti=[("Wikipedia, King and pawn versus king endgame", W+"King_and_pawn_versus_king_endgame"), ("Lichess, Key Squares", "https://lichess.org/practice")]),

dict(id="lucena", cat="finali", titolo="La posizione di Lucena", lato="w",
 sommario="Torre e pedone contro torre: come si costruisce il ponte. Un passo oltre le basi.",
 idee=[("Chi attacca", "Allontana il re avversario, porta la torre in quarta traversa e usala come scudo contro gli scacchi."),
       ("Chi si difende", "Qui è tardi. Per non arrivarci serve la posizione di Philidor, nella prossima lezione.")],
 esempi=[dict(fen="1K1k4/1P6/8/8/8/8/r7/2R5 w - - 0 1",
   pgn="""1. Rd1+ {Il re bianco è davanti al pedone e non riesce a uscire. Per prima cosa allontana il re nero. [%cal Rd1d8]} Ke7 2. Rd4 {La mossa chiave: la torre va in quarta. Il motivo si vede tra poco. [%cal Gd4b4]} Ra1 3. Kc7 {Ora il re esce.} Rc1+ {Il Nero può solo dare scacchi.} 4. Kb6 Rb1+ 5. Kc6 {Il re scende con calma, senza lasciare il pedone.} Rc1+ 6. Kb5 Rb1+ 7. Rb4 {Il ponte: la torre ripara il re e il pedone promuove. [%cal Gb4b1]} Rxb4+ 8. Kxb4 Kd7 9. b8=Q {Promozione.} *""")],
 ricorda=["Pedone in settima, re davanti, re avversario tagliato fuori: si vince.", "Torre in quarta traversa, poi esce il re.", "Alla fine la torre si interpone: è il ponte."],
 fonti=[("Wikipedia, Lucena position", W+"Lucena_position"), ("Lichess, Basic Rook Endgames", "https://lichess.org/practice")]),

dict(id="philidor", cat="finali", titolo="La posizione di Philidor", lato="w",
 sommario="Torre contro torre e pedone: la difesa che ti salva. Un passo oltre le basi.",
 idee=[("Chi attacca", "Prova ad avanzare con il re. Se la torre avversaria sta sulla traversa giusta, dovrai spingere il pedone e perderai il riparo."),
       ("Chi si difende", "Re davanti al pedone, torre in terza traversa (sesta per il Nero). Quando il pedone avanza, vai in fondo e dai scacchi da dietro.")],
 esempi=[dict(sotto="Il Bianco si difende con un pedone in meno", fen="8/8/8/8/4pk2/R7/7r/4K3 b - - 0 1",
   pgn="""1... Rb2 {La torre bianca in terza traversa impedisce al re nero di avanzare. [%cal Ga3h3]}
   (1... e3 {Il pedone avanza e toglie il riparo al suo re.} 2. Ra8 {La torre va subito in fondo, pronta agli scacchi da dietro: patta. [%cal Ga8f8]})
   2. Rc3 {Il Bianco aspetta restando in terza. Non deve fare altro. [%cal Gc3h3]} Ra2 3. Rb3 e3 {Il Nero minaccia di entrare con il re. [%cal Rf4f3]} 4. Rb8 {Ora sì: la torre corre in fondo. [%cal Gb3b8]} Kf3 5. Rf8+ {Scacchi da dietro: il re non ha più il pedone come riparo. [%cal Rf8f3]} Ke4 6. Re8+ Kf4 7. Rf8+ Ke5 8. Re8+ {Il re non trova riparo: patta. [%cal Re8e5]} *""")],
 ricorda=["Torre in terza e aspetta.", "Pedone avanzato: torre in ottava e scacchi.", "Il tuo re resta sulla casa di promozione o accanto."],
 fonti=[("Wikipedia, Philidor position", W+"Philidor_position"), ("Lichess, Basic Rook Endgames", "https://lichess.org/practice")]),
]
