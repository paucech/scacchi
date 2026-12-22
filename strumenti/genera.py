"""Controlla le lezioni e scrive ../lezioni.js. Serve: pip install -U chess"""
import io, json, pathlib, re
import chess, chess.pgn, chess.svg
from lezioni import LEZIONI

QUI = pathlib.Path(__file__).parent
FREQ = json.loads((QUI / "frequenze.json").read_text())
ITA = str.maketrans("KQRBN", "RDTAC")
SEGNI = {1: "!", 2: "?", 3: "!!", 4: "??", 5: "!?", 6: "?!"}


NOMI = {1: "Il pedone", 2: "Il cavallo", 3: "L'alfiere", 4: "La torre", 5: "La donna", 6: "Il re"}


def descrivi(b, m):
    """Testo di riserva per le mosse senza commento."""
    if b.is_castling(m): t = "Arrocco: il re va al sicuro e la torre entra in gioco"
    else: t = f"{NOMI[b.piece_type_at(m.from_square)]} {'cattura' if b.is_capture(m) else 'va'} in {chess.square_name(m.to_square)}"
    if m.promotion: t += " e promuove a donna"
    return t + (", con scacco." if b.gives_check(m) else ".")


def note(n):
    """Commento (senza i segni grafici) e frecce di un nodo."""
    d = {"c": re.sub(r"\s+", " ", re.sub(r"\[%(cal|csl)[^\]]*\]", "", " ".join(n.comments))).strip()}
    if n.arrows(): d["fr"] = [[a.color[0].upper(), chess.square_name(a.tail), chess.square_name(a.head)] for a in n.arrows()]
    return d


def nodo(n, figli=True):
    b, m = n.parent.board(), n.move
    d = {"m": b.san(m).translate(ITA) + "".join(SEGNI.get(x, "") for x in sorted(n.nags)),
         "n": b.fullmove_number, "b": int(b.turn), "da": chess.square_name(m.from_square), "a": chess.square_name(m.to_square),
         "f": n.board().board_fen(), **note(n)}
    d["c"] = d["c"] or descrivi(b, m)
    fq = FREQ.get(b.epd(), {}).get(b.san(m))
    if fq and len(n.parent.variations) > 1: d["p"] = fq
    if figli and n.variations: d["k"] = [nodo(v) for v in n.variations]
    return d


def esempio(e, l):
    g = chess.pgn.read_game(io.StringIO((f'[SetUp "1"]\n[FEN "{e["fen"]}"]\n\n' if "fen" in e else "") + e["pgn"]))
    assert not g.errors, (l["id"], g.errors)
    assert g.board().is_valid(), l["id"]
    assert g.variations, l["id"]
    return {"t": e.get("titolo", ""), "s": e.get("sotto", ""), "l": e.get("lato", l["lato"]), "f": g.board().board_fen(),
            "b": int(g.board().turn), "k": [nodo(v) for v in g.variations], **note(g)}


def partite():
    """Partite celebri per la pagina iniziale: una riga di intestazione e tutte le posizioni."""
    out = []
    with open(QUI / "partite.pgn", encoding="utf-8") as f:
        while g := chess.pgn.read_game(f):
            H = g.headers
            assert not g.errors and H["Result"] in ("1-0", "0-1"), H["Event"]
            fine = "Matto, vince" if g.end().board().is_checkmate() else "Vince"
            out.append({"t": H["Event"], "s": H["Site"], "d": H["Annotator"], "e": f"{fine} il {'Bianco' if H['Result'] == '1-0' else 'Nero'}",
                        "m": [{k: v for k, v in nodo(n, False).items() if k in ("m", "da", "a", "b", "f")} for n in g.mainline()]})
    return out


def main():
    ids = [l["id"] for l in LEZIONI]
    assert len(ids) == len(set(ids)), "id doppi"
    dati = [{**{k: l[k] for k in ("id", "cat", "titolo", "sommario", "idee", "ricorda", "fonti")},
             "es": [esempio(e, l) for e in l["esempi"]]} for l in LEZIONI]
    pezzi = {k: re.sub(r' (id|class)="[^"]*"', '', v) for k, v in chess.svg.PIECES.items()}
    js, pj = (json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in (dati, partite()))
    (QUI.parent / "lezioni.js").write_text(
        "// File generato da strumenti/genera.py: modifica strumenti/lezioni.py\n"
        f"const LEZIONI={js};\nconst PARTITE={pj};\nconst PEZZI={json.dumps(pezzi)};\n", encoding="utf-8")
    print(len(dati), "lezioni,", sum(len(l["es"]) for l in dati), "esempi")


if __name__ == "__main__":
    main()
