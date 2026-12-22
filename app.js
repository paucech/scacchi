"use strict";
const app = document.getElementById("app");
const FASI = [
  ["aperture", "Aperture", "Le prime mosse: molti pezzi, poco spazio."],
  ["mediogioco", "Mediogioco", "Il combattimento: qui si vincono e si perdono i pezzi."],
  ["finali", "Finali", "Pochi pezzi, molta precisione. Il re diventa forte."]];
const PERCORSO = ["principi", "barbiere", "italiana", "caro-kann", "donna-rifiutato", "forchetta", "matto-donna"];
const COLONNE = "abcdefgh";
const h = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const lato = b => b ? "Bianco" : "Nero";
const lezione = id => LEZIONI.find(l => l.id === id);
const calmo = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const pezzo = p => `<svg viewBox="0 0 45 45" aria-hidden="true">${PEZZI[p]}</svg>`;
const icona = d => `<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
const IC = { inizio: "M6 5v14M18 6l-8 6 8 6z", indietro: "M15 5l-7 7 7 7", avanti: "M9 5l7 7-7 7", play: "M8 5l11 7-11 7z", pausa: "M8 5v14M16 5v14",
  gira: "M7 4v14M3.500 14.500L7 18l3.500-3.500M17 20V6M13.500 9.500L17 6l3.500 3.500", suono: "M4 9.500v5h3.500L12 19V5L7.500 9.500zM15.500 9a4 4 0 010 6M18 6.500a8 8 0 010 11", muto: "M4 9.500v5h3.500L12 19V5L7.500 9.500zM16 9.500l5 5M21 9.500l-5 5", ok: "M5 12.500l4.500 4.500L19 7", altra: "M4 7h3.500l9 10H20M17 14l3 3-3 3M4 17h3.500l2.500-2.800M13.500 9.800L16.500 7H20M17 4l3 3-3 3" };

/* ---- preferenze e lezioni finite, solo su questo dispositivo ---- */
const memoria = { suoni: true, viste: [], giro: [], ultima: -1 };
try { Object.assign(memoria, JSON.parse(localStorage.getItem("scacchi") || "{}")); } catch { /* memoria non disponibile: si parte da zero */ }
function salva() { try { localStorage.setItem("scacchi", JSON.stringify(memoria)); } catch { /* il sito funziona lo stesso */ } }
const vista = id => memoria.viste.includes(id);
const tappa = () => { const i = PERCORSO.findIndex(id => !vista(id)); return i < 0 ? PERCORSO.length : i; };

/* ---- scacchiera: i pezzi restano gli stessi elementi e scivolano da una casa all'altra ---- */
const leggi = fen => {
  const m = new Map();
  fen.split("/").forEach((riga, r) => { let c = 0; for (const x of riga) if (+x) c += +x; else m.set(COLONNE[c++] + (8 - r), x); });
  return m;
};
class Tavola {
  constructor(el, { coord = true } = {}) {
    this.el = el; this.coord = coord; this.pezzi = new Map(); this.gira = false;
    el.innerHTML = `<div class="case">${Array.from({ length: 64 }, (_, i) => `<i class="${(i + (i >> 3)) % 2 ? "s" : ""}">${coord && i > 55 ? "<b></b>" : ""}</i>`).join("")}</div><div class="pezzi"></div><svg class="fr" viewBox="0 0 8 8" aria-hidden="true"></svg>`;
    [this.caselle, this.strato, this.frecce] = [el.firstChild.children, el.children[1], el.children[2]];
  }
  xy(casa) { const c = COLONNE.indexOf(casa[0]), r = 8 - casa[1]; return this.gira ? [7 - c, 7 - r] : [c, r]; }
  posa(p, casa) { const [x, y] = this.xy(casa); p.style.transform = `translate(${x * 100}%,${y * 100}%)`; }
  crea(tipo, casa) {
    const p = document.createElement("div"); p.className = "pz"; p.innerHTML = pezzo(tipo); p.tipo = tipo;
    this.posa(p, casa); this.strato.append(p); return p;
  }
  mostra(fen, { gira = false, mossa, frecce = [], subito = false } = {}) {
    this.el.classList.toggle("fermo", subito);
    const nuovi = leggi(fen), liberi = new Map(), dopo = new Map(), mancano = [];
    this.gira = gira;
    for (const [casa, p] of this.pezzi) nuovi.get(casa) === p.tipo ? dopo.set(casa, p) : liberi.set(casa, p);
    for (const [casa, t] of nuovi) if (!dopo.has(casa)) mancano.push([casa, t]);
    for (const [casa, t] of mancano) {
      // prima il pezzo che ha mosso (anche se è stato promosso), poi il più vicino dello stesso tipo
      let da = mossa && mossa.a === casa && liberi.has(mossa.da) ? mossa.da : null;
      if (!da) {
        const [x, y] = this.xy(casa); let min = 99;
        for (const [c, p] of liberi) if (p.tipo === t) { const [X, Y] = this.xy(c), d = Math.hypot(X - x, Y - y); if (d < min) { min = d; da = c; } }
      }
      let p;
      if (da) {
        p = liberi.get(da); liberi.delete(da);
        if (p.tipo !== t) { p.innerHTML = pezzo(t); p.tipo = t; }
        p.classList.add("muove"); setTimeout(() => p.classList.remove("muove"), 420);
      } else p = this.crea(t, casa);
      dopo.set(casa, p);
    }
    for (const p of liberi.values()) { p.classList.add("esce"); setTimeout(() => p.remove(), subito ? 0 : 260); }
    this.pezzi = dopo;
    for (const [casa, p] of dopo) { this.posa(p, casa); p.classList.remove("caduto"); }

    const casella = s => { const [x, y] = this.xy(s); return this.caselle[y * 8 + x]; };
    for (const c of this.caselle) c.classList.remove("u", "scacco");
    if (this.coord) for (let i = 0; i < 8; i++) {
      this.caselle[i * 8].dataset.r = gira ? i + 1 : 8 - i; this.caselle[56 + i].firstChild.textContent = COLONNE[gira ? 7 - i : i];
    }
    if (mossa) {
      casella(mossa.da).classList.add("u"); casella(mossa.a).classList.add("u");
      if (/[+#]/.test(mossa.m)) {
        const re = [...dopo].find(([, p]) => p.tipo === (mossa.b ? "k" : "K"));
        casella(re[0]).classList.add("scacco");
        if (mossa.m.includes("#")) re[1].classList.add("caduto");
      }
    }
    this.frecce.innerHTML = frecce.map(f => this.segno(f)).join("");
    if (subito) { this.el.offsetWidth; this.el.classList.remove("fermo"); }
  }
  segno([col, da, a]) {
    const [x, y] = this.xy(da).map(v => v + .5), [X, Y] = this.xy(a).map(v => v + .5);
    if (col === "B") return `<circle class="B" cx="${x}" cy="${y}" r=".16"/>`;
    if (da === a) return `<circle class="anello ${col}" cx="${x}" cy="${y}" r=".43"/>`;
    const L = Math.hypot(X - x, Y - y), u = (X - x) / L, v = (Y - y) / L, bx = X - u * .42, by = Y - v * .42;
    return `<g class="${col}"><path class="asta" pathLength="1" d="M${x + u * .3} ${y + v * .3}L${bx} ${by}"/>` +
      `<path class="punta" d="M${X - u * .08} ${Y - v * .08}L${bx - v * .19} ${by + u * .19}L${bx + v * .19} ${by - u * .19}z"/></g>`;
  }
}

/* ---- pagina iniziale ---- */
let fermaDemo = () => {}, scorrimento = 0;
function casa() {
  document.title = "Lezioni di scacchi per principianti";
  const t = tappa(), fine = t === PERCORSO.length;
  const voci = ls => `<ul>${ls.map(l => `<li><a href="#/${l.id}"><b>${h(l.titolo)}${vista(l.id) ? `<em>${icona(IC.ok)}finita</em>` : ""}</b><span>${h(l.sommario)}</span></a></li>`).join("")}</ul>`;
  app.innerHTML = `<header class="capo"><div class="largo">
      <div class="testo"><h1>Lezioni di scacchi</h1>
        <p>Per chi conosce le regole e vuole iniziare a giocare bene. Ogni lezione si segue sulla scacchiera, una mossa alla volta.</p>
        <div class="azioni"><a class="primo" href="#/${PERCORSO[fine ? 0 : t]}">${t && !fine ? "Continua il percorso" : "Inizia il percorso"}</a><a href="#/regole">Ripassa le regole</a></div></div>
      <figure class="demo"><div class="sc" role="img"></div>
        <figcaption><div><b></b><span></span><small></small></div><div class="tasti"><button data-demo></button><button data-altra>${icona(IC.altra)}Altra partita</button></div></figcaption></figure>
    </div></header>
    <div class="largo">
    <section class="percorso"><h2>Percorso consigliato</h2>
      <p>${fine ? "Percorso finito: il pedone è arrivato in fondo ed è diventato donna." : "Sette lezioni nell'ordine giusto. Il pedone avanza ogni volta che ne finisci una."}</p>
      <ol>${PERCORSO.map((id, i) => `<li${i === t ? ' class="qui"' : ""}><a href="#/${id}"><i>${i === t ? `<span class="pedone">${pezzo("P")}</span>` : vista(id) ? icona(IC.ok) : ""}</i><b>${h(lezione(id).titolo)}</b></a></li>`).join("")}
        <li class="meta"><div><i>${fine ? `<span class="pedone">${pezzo("Q")}</span>` : pezzo("Q")}</i><b>Promozione</b></div></li></ol></section>
    <nav class="salti" aria-label="Categorie">${FASI.map(([id, nome]) => `<button data-salta="${id}">${nome}</button>`).join("")}</nav>
    <div class="fasi">${FASI.map(([id, nome, testo]) => {
      const ls = LEZIONI.filter(l => l.cat === id);
      const gruppi = id !== "aperture" ? voci(ls) :
        "<h3>Per iniziare</h3>" + voci(ls.slice(0, 2)) +
        "<h3>Con il Bianco</h3>" + voci(ls.slice(2).filter(l => l.es[0].l === "w")) +
        "<h3>Con il Nero</h3>" + voci(ls.slice(2).filter(l => l.es[0].l === "b"));
      return `<section class="fase" id="${id}"><header><div class="sc" data-mini="${id}" aria-hidden="true"></div>
        <div><h2>${nome}</h2><p>${testo}</p></div></header>${gruppi}</section>`;
    }).join("")}</div>
    <footer class="note"><p><b>Notazione italiana.</b> R re, D donna, T torre, A alfiere, C cavallo. Il segno ? indica un errore, ! una mossa forte.</p>
    <p><b>Frecce.</b> Rosse per gli attacchi, verdi per difese e piani, gialle per le case da osservare.</p>
    <p><b>Percentuali.</b> Indicano quanto spesso una risposta è stata giocata in circa 19.000 partite tra dilettanti su Lichess (<a href="https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-10-01">raccolta pubblica</a>).</p>
    <p><b>Fonti.</b> Sono elencate in fondo a ogni lezione. Pezzi disegnati da Colin M.L. Burnett.</p>
    ${memoria.viste.length ? `<p><b>Progressi.</b> Le lezioni finite sono ricordate solo su questo dispositivo. <button data-azzera>Azzera i progressi</button></p>` : ""}</footer></div>`;
  // le tre scacchiere sono posizioni vere, prese dalle lezioni: si svuotano andando avanti
  let n = lezione("principi").es[0]; while (n.k) n = n.k[0];
  const mini = { aperture: n.f, mediogioco: lezione("difensore").es[0].f, finali: lezione("re-pedone").es[0].f };
  app.querySelectorAll("[data-mini]").forEach(e => new Tavola(e, { coord: false }).mostra(mini[e.dataset.mini], { subito: true }));
  demo(); passeggiata(t);
}
/* una partita diversa a ogni visita: si pesca da un mazzo mescolato, che si rifà solo quando è finito */
let partita;
function pesca() {
  let g = memoria.giro.filter(i => PARTITE[i]);
  if (!g.length) {
    g = PARTITE.map((_, i) => i).filter(i => i !== memoria.ultima);
    for (let i = g.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [g[i], g[j]] = [g[j], g[i]]; }
  }
  memoria.ultima = g.pop(); memoria.giro = g; salva();
  return PARTITE[memoria.ultima];
}
function demo() {
  partita ??= pesca();
  const mosse = [{ f: "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR" }, ...partita.m];
  const el = app.querySelector(".demo"), b = el.querySelector("[data-demo]"), [titolo, chi, nota] = el.querySelectorAll("figcaption b, figcaption span, figcaption small");
  titolo.textContent = partita.t; chi.textContent = partita.s;
  el.querySelector(".sc").setAttribute("aria-label", `${partita.t}, ${partita.s}: la partita si gioca da sola`);
  const tav = new Tavola(el.querySelector(".sc"), { coord: false });
  let i = 0, timer = 0;
  const mostra = subito => {
    tav.mostra(mosse[i].f, { mossa: i ? mosse[i] : null, subito });
    nota.textContent = i === mosse.length - 1 ? partita.e + "." : partita.d;
  };
  const bottone = () => { const p = timer ? "Pausa" : i === mosse.length - 1 ? "Rivedi" : "Guarda"; b.innerHTML = icona(timer ? IC.pausa : IC.play) + p; };
  const ferma = () => { clearInterval(timer); timer = 0; if (b.isConnected) bottone(); };
  const passo = () => { if (document.hidden) return; i++; mostra(); if (i === mosse.length - 1) ferma(); };
  const parti = () => { if (i === mosse.length - 1) { i = 0; mostra(); } timer = setInterval(passo, 1300); bottone(); };
  b.onclick = () => timer ? ferma() : parti();
  el.querySelector("[data-altra]").onclick = () => { ferma(); partita = pesca(); demo(); };
  mostra(true); fermaDemo = ferma;
  calmo() ? bottone() : parti();
}
function passeggiata(t) {
  // il pedone percorre le tappe già fatte e si ferma sulla prossima
  const p = app.querySelector(".pedone"), righe = [...app.querySelectorAll(".percorso i")];
  if (!p || calmo() || !("IntersectionObserver" in window)) return;
  const oss = new IntersectionObserver(([e]) => {
    if (!e.isIntersecting) return;
    oss.disconnect();
    const arrivo = righe[t].getBoundingClientRect(), k = [];
    for (let i = 0; i <= t; i++) {
      const r = righe[i].getBoundingClientRect(), x = r.left - arrivo.left, y = r.top - arrivo.top;
      if (i) k.push({ transform: `translate(${(k.at(-1).x + x) / 2}px,${(k.at(-1).y + y) / 2 - 16}px)`, easing: "ease-in" });
      k.push({ transform: `translate(${x}px,${y}px)`, easing: "ease-out", x, y });
    }
    if (!t) k.push({ transform: "translate(0,-14px)", easing: "ease-in" }, { transform: "none" });
    p.animate(k.map(({ transform, easing }) => ({ transform, easing: easing || "linear" })), { duration: 380 * Math.max(1, t), delay: 200, fill: "backwards" });
  }, { threshold: .6 });
  oss.observe(p.closest("li"));
}

/* ---- lezione ---- */
let L, E, via, gira, tavola, auto = 0;            // lezione, esempio, mosse scelte finora (indici), orientamento
const cammino = () => via.reduce((p, i) => [...p, p.at(-1).k[i]], [E]);
const numero = n => n.n + (n.b ? "." : "...");

function apri(l) {
  L = l;
  document.title = `${l.titolo} | Lezioni di scacchi`;
  const i = LEZIONI.indexOf(l), pr = LEZIONI[i - 1], su = LEZIONI[i + 1], t = PERCORSO.indexOf(l.id);
  app.innerHTML = `<div class="largo pagina"><div class="barra"><a href="#/">Tutte le lezioni</a>
      ${t < 0 ? "" : `<p class="tappa"><span aria-hidden="true">${PERCORSO.map((_, j) => `<i class="${j === t ? "ora" : ""}"></i>`).join("")}</span>Tappa ${t + 1} di ${PERCORSO.length}</p>`}<button data-v="suoni"></button></div>
   <article class="lez">
    <header class="testa"><h1>${h(l.titolo)}</h1><p class="som">${h(l.sommario)}</p></header>
    <div class="sinistra"><div class="tavolo-box">
      ${l.es.length > 1 ? `<div class="linguette" role="group" aria-label="Esempi">${l.es.map((e, j) => `<button data-es="${j}">${h(e.t)}</button>`).join("")}</div>` : ""}
      <p class="sotto" hidden></p>
      <div class="tavolo"><div class="sc" id="sc" role="img"></div></div>
      <div class="comandi"><button data-v="inizio" aria-label="Torna all'inizio" title="Torna all'inizio">${icona(IC.inizio)}</button><button data-v="indietro" aria-label="Mossa precedente" title="Mossa precedente">${icona(IC.indietro)}</button>
        <button data-v="avanti" class="av">Avanti${icona(IC.avanti)}</button><button data-v="auto"></button><button data-v="gira" aria-label="Gira la scacchiera" title="Gira la scacchiera">${icona(IC.gira)}</button></div>
    </div></div>
    <div class="destra">
      <section class="voce" aria-live="polite"></section>
      <nav class="mosse" aria-label="Mosse"></nav>
    </div>
    <div class="appunti">
      <section class="blocco"><h2>${l.cat === "regole" ? "Come finisce" : "Il piano"}</h2><dl>${l.idee.map(([t, d]) => `<div><dt>${h(t)}</dt><dd>${h(d)}</dd></div>`).join("")}</dl></section>
      <section class="blocco"><h2>Da ricordare</h2><ul>${l.ricorda.map(r => `<li>${h(r)}</li>`).join("")}</ul></section>
      <section class="blocco"><h2>Fonti</h2><ul>${l.fonti.map(([t, u]) => `<li><a href="${h(u)}" target="_blank" rel="noopener">${h(t)}</a></li>`).join("")}</ul></section>
    </div></article>
    <nav class="altre" aria-label="Altre lezioni">${pr ? `<a href="#/${pr.id}">Precedente: ${h(pr.titolo)}</a>` : "<span></span>"}${su ? `<a href="#/${su.id}">Successiva: ${h(su.titolo)}</a>` : ""}</nav></div>`;
  tavola = new Tavola(document.getElementById("sc"));
  tastoSuoni(); esempio(0, true);
}
function tastoSuoni() {
  const b = app.querySelector("[data-v=suoni]");
  b.innerHTML = icona(memoria.suoni ? IC.suono : IC.muto) + (memoria.suoni ? "Suoni attivi" : "Suoni spenti");
  b.setAttribute("aria-pressed", memoria.suoni);
}
function esempio(j, subito) {
  E = L.es[j]; via = []; gira = E.l === "b"; ferma();
  app.querySelectorAll("[data-es]").forEach(b => b.setAttribute("aria-pressed", +b.dataset.es === j));
  const s = app.querySelector(".sotto"); s.textContent = E.s; s.hidden = !E.s;
  disegna(subito);
}
function disegna(subito) {
  const p = cammino(), n = p.at(-1), figli = n.k || [];
  tavola.mostra(n.f, { gira, mossa: via.length ? n : null, frecce: n.fr, subito });
  tavola.el.setAttribute("aria-label", via.length ? `Posizione dopo ${numero(n)} ${n.m}` : "Posizione iniziale");
  if (!figli.length && !vista(L.id)) { memoria.viste.push(L.id); salva(); suona("finita", .75); }
  const tocca = via.length ? !n.b : E.b, t = PERCORSO.indexOf(L.id), pross = PERCORSO[t + 1];
  const prec = p.at(-2), altre = prec ? prec.k.map((_, j) => j).filter(j => j !== via.at(-1)) : [];
  app.querySelector(".voce").innerHTML =
    (via.length ? `<p class="mossa${/\?/.test(n.m) ? " errore" : ""}">${numero(n)} ${n.m}</p><p>${h(n.c)}</p>`
      : `<p class="mossa">Muove il ${lato(tocca)}</p><p>${h(n.c || "Premi Avanti per vedere la prima mossa.")}</p>`) +
    (figli.length > 1 ? `<div class="bivio"><p>Il ${lato(tocca)} può giocare:</p><div>${figli.map((k, i) =>
      `<button data-k="${i}"><b>${k.m}</b>${k.p ? `<small>${k.p}% delle partite</small><span class="quota" style="--q:${k.p}%"></span>` : ""}</button>`).join("")}</div></div>` : "") +
    (altre.length ? `<p class="altra">Altra possibilità: ${altre.map(j => `<button data-via="${[...via.slice(0, -1), j]}">${numero(prec.k[j])} ${prec.k[j].m}</button>`).join(" ")}</p>` : "") +
    (figli.length ? "" : `<p class="finita">${icona(IC.ok)}Fine di questa linea.${t < 0 ? "" : pross ? ` <a href="#/${pross}">Prossima tappa: ${h(lezione(pross).titolo)}</a>` : ` <a href="#/">${tappa() === PERCORSO.length ? "Percorso finito: guarda il pedone" : "Torna al percorso"}</a>`}</p>`);
  // il formulario: una riga per mossa, Bianco e Nero; il puntino segna dove si può scegliere
  const righe = [];
  for (let nodo = E, idx = []; nodo.k;) {
    const i = via[idx.length] ?? 0, k = nodo.k[i], bivio = nodo.k.length > 1; idx = [...idx, i];
    if (k.b || !righe.length) righe.push(`<li><span>${k.n}.</span>${k.b ? "" : "<span>...</span>"}`);
    righe[righe.length - 1] += `<button data-via="${idx}"${bivio ? ' class="snodo" title="Qui si può scegliere"' : ""}${idx.length === via.length ? ' aria-current="step"' : ""}>${k.m}</button>`;
    nodo = k;
  }
  app.querySelector(".mosse").innerHTML = `<ol class="${righe.length > 5 ? "lunga" : ""}">${righe.join("</li>")}</li></ol>`;
  const ab = (v, x) => { app.querySelector(`[data-v=${v}]`).disabled = x; };
  ab("inizio", !via.length); ab("indietro", !via.length); ab("avanti", !figli.length);
  app.querySelector("[data-v=avanti]").innerHTML = figli.length > 1 ? "Scegli" : "Avanti" + icona(IC.avanti);
}
function gioca(i) {
  via.push(i); disegna();
  const m = cammino().at(-1).m;
  suona(m.includes("#") ? "matto" : m.includes("=") ? "promozione" : m.includes("+") ? "scacco" : m.startsWith("O-O") ? "arrocco" : m.includes("x") ? "cattura" : "mossa", .25, m);
  if (L.id === "partita-opera" && cammino().at(-1).b && m.startsWith("Txd7")) urla();      // 13.Txd7: Morphy sacrifica davvero la torre
}
/* riproduzione automatica: lascia il tempo di leggere, e ai bivi quello di scegliere prima di seguire la prima risposta */
function tastoAuto(testo, dentro, attivo) {
  const b = app.querySelector("[data-v=auto]"); if (!b) return;
  b.innerHTML = dentro; b.title = testo; b.setAttribute("aria-label", testo); b.classList.toggle("attivo", attivo);
}
function ferma() {
  clearTimeout(auto); auto = 0;
  tastoAuto("Riproduci da solo", icona(IC.play), false);
  app.querySelector(".bivio .conto")?.remove();
}
const attesa = () => { const n = cammino().at(-1); return Math.min(6000, (n.k.length > 1 ? 3000 : 1100) + n.c.length * 28); };
function riproduci(ms) {
  const conto = `<span class="conto" style="--ms:${ms}ms"></span>`;
  tastoAuto("Metti in pausa", icona(IC.pausa) + conto, true);
  app.querySelector(".bivio button")?.insertAdjacentHTML("beforeend", conto);
  auto = setTimeout(() => { gioca(0); cammino().at(-1).k ? riproduci(attesa()) : ferma(); }, ms);
}
function chiediScelta() {
  const b = app.querySelector(".bivio");
  b.classList.remove("richiamo"); b.offsetWidth; b.classList.add("richiamo");
  b.scrollIntoView({ block: "nearest", behavior: calmo() ? "auto" : "smooth" });
  b.querySelector("button").focus({ preventScroll: true });
}
function comando(v) {
  if (v === "suoni") { memoria.suoni = !memoria.suoni; salva(); tastoSuoni(); return suona("mossa"); }
  if (v === "auto") {
    if (auto) return ferma();
    if (!cammino().at(-1).k) { via = []; disegna(); }      // a fine linea riparte dall'inizio
    return riproduci(200);
  }
  ferma();
  if (v === "avanti") { const k = cammino().at(-1).k; if (k) k.length > 1 ? chiediScelta() : gioca(0); return; }
  if (v === "gira") { gira = !gira; suona("gira"); return disegna(); }
  if (!via.length) return;
  via = v === "inizio" ? [] : via.slice(0, -1);
  suona("indietro", .1); disegna();
}
app.addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  const d = b.dataset;
  if (d.salta) document.getElementById(d.salta).scrollIntoView({ behavior: calmo() ? "auto" : "smooth" });
  else if ("azzera" in d) { memoria.viste = []; salva(); rotta(); }
  else if (d.v) comando(d.v);
  else if (d.es) { suona("indietro"); esempio(+d.es); }
  else if (d.k) { const andava = auto; ferma(); gioca(+d.k); if (andava && cammino().at(-1).k) riproduci(attesa()); (app.querySelector("[data-v=avanti]:enabled") || app.querySelector("[data-v=indietro]")).focus({ preventScroll: true }); }
  else if (d.via) { ferma(); via = d.via.split(",").map(Number); suona("mossa", .1); disegna(); app.querySelector(".mosse [aria-current]").focus({ preventScroll: true }); }
});
addEventListener("keydown", e => {
  if (!document.getElementById("sc") || e.altKey || e.ctrlKey || e.metaKey) return;
  const v = { ArrowRight: "avanti", ArrowLeft: "indietro", Home: "inizio" }[e.key];
  if (v) { e.preventDefault(); if (!e.repeat) comando(v); }
});
document.addEventListener("visibilitychange", () => { if (document.hidden) ferma(); });
app.addEventListener("click", e => { if (e.target.closest(".fase a, .percorso a")) scorrimento = scrollY; }, true);

function rotta() {
  ferma(); fermaDemo(); if (document.querySelector(".sorpresa")) zitta();
  const l = lezione(location.hash.slice(2));
  l ? apri(l) : casa();
  scrollTo({ top: l ? 0 : scorrimento, behavior: "instant" });
}
addEventListener("hashchange", () => document.startViewTransition && !calmo() ? document.startViewTransition(rotta) : rotta());
rotta();
