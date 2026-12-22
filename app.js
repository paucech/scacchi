"use strict";
const app = document.getElementById("app");
const FASI = [
  ["aperture", "Aperture", "Le prime mosse: molti pezzi, poco spazio."],
  ["mediogioco", "Mediogioco", "Il combattimento: qui si vincono e si perdono i pezzi."],
  ["finali", "Finali", "Pochi pezzi, molta precisione. Il re diventa forte."]];
const COLONNE = "abcdefgh";
const h = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const lato = b => b ? "Bianco" : "Nero";

/* ---- scacchiera ---- */
function scacchiera(fen, { gira = false, mossa, frecce = [], coord = true } = {}) {
  const pezzi = {};
  fen.split("/").forEach((riga, r) => {
    let c = 0;
    for (const x of riga) if (+x) c += +x; else pezzi[COLONNE[c++] + (8 - r)] = x;
  });
  let out = "";
  for (let i = 0; i < 64; i++) {
    const c = gira ? 7 - i % 8 : i % 8, r = gira ? 1 + (i >> 3) : 8 - (i >> 3), casa = COLONNE[c] + r, p = pezzi[casa];
    out += `<div data-c="${casa}" class="${(c + r) % 2 ? "s" : ""}${mossa && (mossa.da === casa || mossa.a === casa) ? " u" : ""}">` +
      (p ? `<svg class="pz" viewBox="0 0 45 45" aria-hidden="true">${PEZZI[p]}</svg>` : "") +
      (coord && i % 8 === 0 ? `<span class="tr">${r}</span>` : "") + (coord && i > 55 ? `<span class="cl">${COLONNE[c]}</span>` : "") + "</div>";
  }
  const xy = s => { const c = COLONNE.indexOf(s[0]), r = 8 - s[1]; return gira ? [7.5 - c, 7.5 - r] : [c + .5, r + .5]; };
  const COL = { R: "#d0341a", G: "#0f7a53", Y: "#f5b819" };
  const fr = frecce.map(([col, da, a]) => {
    const [x, y] = xy(da), [X, Y] = xy(a), f = COL[col] || COL.G;
    if (da === a) return `<circle cx="${x}" cy="${y}" r=".44" fill="none" stroke="${f}" stroke-width=".09"/>`;
    const L = Math.hypot(X - x, Y - y), u = (X - x) / L, v = (Y - y) / L, bx = X - u * .42, by = Y - v * .42;
    return `<g fill="${f}" stroke="${f}"><path d="M${x + u * .3} ${y + v * .3}L${bx} ${by}" stroke-width=".13" fill="none"/>` +
      `<path stroke="none" d="M${X - u * .08} ${Y - v * .08}L${bx - v * .19} ${by + u * .19}L${bx + v * .19} ${by - u * .19}z"/></g>`;
  }).join("");
  return out + (fr ? `<svg class="fr" viewBox="0 0 8 8" opacity=".82" aria-hidden="true">${fr}</svg>` : "");
}

/* ---- pagina iniziale ---- */
function casa() {
  document.title = "Lezioni di scacchi per principianti";
  // la scacchiera di ogni fase è una posizione vera, presa dalle lezioni: si svuota andando avanti
  const mini = { aperture: finale("principi"), mediogioco: lezione("difensore").es[0].f, finali: lezione("re-pedone").es[0].f };
  const voci = ls => `<ul>${ls.map(l => `<li><a href="#/${l.id}"><b>${h(l.titolo)}</b><span>${h(l.sommario)}</span></a></li>`).join("")}</ul>`;
  app.innerHTML = `<header class="capo"><h1>Lezioni di scacchi</h1>
    <p>Per chi conosce le regole e vuole iniziare a giocare bene. Ogni lezione si segue sulla scacchiera, una mossa alla volta.</p>
    <nav class="salti" aria-label="Categorie">${FASI.map(([id, nome]) => `<button data-salta="${id}">${nome}</button>`).join("")}</nav></header>
    <div class="fasi">${FASI.map(([id, nome, testo]) => {
      const ls = LEZIONI.filter(l => l.cat === id);
      const gruppi = id !== "aperture" ? voci(ls) :
        "<h3>Per iniziare</h3>" + voci(ls.slice(0, 2)) +
        "<h3>Con il Bianco</h3>" + voci(ls.slice(2).filter(l => l.es[0].l === "w")) +
        "<h3>Con il Nero</h3>" + voci(ls.slice(2).filter(l => l.es[0].l === "b"));
      return `<section class="fase" id="${id}"><header><div class="sc" aria-hidden="true">${scacchiera(mini[id], { coord: false })}</div>
        <div><h2>${nome}</h2><p>${testo}</p></div></header>${gruppi}</section>`;
    }).join("")}</div>
    <footer class="note"><p><b>Notazione italiana.</b> R re, D donna, T torre, A alfiere, C cavallo. Il segno ? indica un errore, ! una mossa forte.</p>
    <p><b>Frecce.</b> Rosse per gli attacchi, verdi per difese e piani, gialle per le case da osservare.</p>
    <p><b>Percentuali.</b> Indicano quanto spesso una risposta è stata giocata in circa 19.000 partite tra dilettanti su Lichess (<a href="https://github.com/rfordatascience/tidytuesday/tree/main/data/2024/2024-10-01">raccolta pubblica</a>).</p>
    <p><b>Fonti.</b> Sono elencate in fondo a ogni lezione. Pezzi disegnati da Colin M.L. Burnett.</p></footer>`;
}
const lezione = id => LEZIONI.find(l => l.id === id);
function finale(id) { let n = lezione(id).es[0]; while (n.k) n = n.k[0]; return n.f; }

/* ---- lezione ---- */
let L, E, via, gira;            // lezione, esempio, mosse scelte finora (indici), orientamento
const cammino = () => via.reduce((p, i) => [...p, p.at(-1).k[i]], [E]);
const numero = n => n.n + (n.b ? "." : "...");

function apri(l) {
  L = l;
  document.title = `${l.titolo} | Lezioni di scacchi`;
  const i = LEZIONI.indexOf(l), pr = LEZIONI[i - 1], su = LEZIONI[i + 1];
  app.innerHTML = `<a class="indietro" href="#/">Tutte le lezioni</a>
   <article class="lez">
    <header class="testa"><h1>${h(l.titolo)}</h1><p class="som">${h(l.sommario)}</p></header>
    <div class="sinistra"><div class="tavolo-box">
      ${l.es.length > 1 ? `<div class="linguette" role="group" aria-label="Esempi">${l.es.map((e, j) => `<button data-es="${j}">${h(e.t)}</button>`).join("")}</div>` : ""}
      <p class="sotto" hidden></p>
      <div class="tavolo"><div class="sc" id="sc" role="img"></div></div>
      <div class="comandi"><button data-v="inizio">Inizio</button><button data-v="indietro">Indietro</button>
        <button data-v="avanti" class="av">Avanti</button><button data-v="gira" aria-label="Gira la scacchiera">Gira</button></div>
    </div></div>
    <div class="destra">
      <section class="voce" aria-live="polite"></section>
      <nav class="mosse" aria-label="Mosse"></nav>
      <section class="blocco"><h2>Il piano</h2><dl>${l.idee.map(([t, d]) => `<div><dt>${h(t)}</dt><dd>${h(d)}</dd></div>`).join("")}</dl></section>
      <section class="blocco"><h2>Da ricordare</h2><ul>${l.ricorda.map(r => `<li>${h(r)}</li>`).join("")}</ul></section>
      <section class="blocco"><h2>Fonti</h2><ul>${l.fonti.map(([t, u]) => `<li><a href="${h(u)}" target="_blank" rel="noopener">${h(t)}</a></li>`).join("")}</ul></section>
    </div></article>
    <nav class="altre" aria-label="Altre lezioni">${pr ? `<a href="#/${pr.id}">Precedente: ${h(pr.titolo)}</a>` : "<span></span>"}${su ? `<a href="#/${su.id}">Successiva: ${h(su.titolo)}</a>` : ""}</nav>`;
  esempio(0);
}
function esempio(j) {
  E = L.es[j]; via = []; gira = E.l === "b";
  app.querySelectorAll("[data-es]").forEach(b => b.setAttribute("aria-pressed", +b.dataset.es === j));
  const s = app.querySelector(".sotto"); s.textContent = E.s; s.hidden = !E.s;
  disegna();
}
function disegna(anima) {
  const p = cammino(), n = p.at(-1), sc = document.getElementById("sc"), figli = n.k || [];
  sc.innerHTML = scacchiera(n.f, { gira, mossa: via.length ? n : null, frecce: n.fr });
  sc.setAttribute("aria-label", via.length ? `Posizione dopo ${numero(n)} ${n.m}` : "Posizione iniziale");
  if (anima && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const a = sc.querySelector(`[data-c=${n.a}]`), d = sc.querySelector(`[data-c=${n.da}]`);
    a.style.zIndex = 1;
    a.querySelector(".pz").animate([{ transform: `translate(${d.offsetLeft - a.offsetLeft}px,${d.offsetTop - a.offsetTop}px)` }, { transform: "none" }], { duration: 180, easing: "ease-out" });
  }
  const tocca = via.length ? !n.b : E.b;
  app.querySelector(".voce").innerHTML =
    (via.length ? `<p class="mossa${/\?/.test(n.m) ? " errore" : ""}">${numero(n)} ${n.m}</p><p>${h(n.c || "")}</p>`
      : `<p class="mossa">Muove il ${lato(tocca)}</p><p>Premi Avanti per vedere la prima mossa.</p>`) +
    (figli.length > 1 ? `<div class="bivio"><p>Il ${lato(tocca)} può giocare:</p><div>${figli.map((k, i) =>
      `<button data-k="${i}"><b>${k.m}</b>${k.p ? `<small>${k.p}% delle partite</small>` : ""}</button>`).join("")}</div></div>` : "") +
    (figli.length ? "" : "<p>Fine di questa linea.</p>");
  // linea completa: mosse scelte, poi la continuazione principale; a ogni bivio l'alternativa
  let nodo = E, idx = [], out = "", prima = true;
  while (nodo.k) {
    const i = via[idx.length] ?? 0, k = nodo.k[i], qui = [...idx, i];
    out += `<span>${k.b || prima ? numero(k) : ""}<button data-via="${qui}"${qui.length === via.length ? ' aria-current="step"' : ""}>${k.m}</button></span> `;
    prima = false;
    nodo.k.forEach((x, j) => { if (j !== i) { out += `<span class="alt">oppure <button data-via="${[...idx, j]}">${numero(x)} ${x.m}</button></span> `; prima = true; } });
    nodo = k; idx = qui;
  }
  app.querySelector(".mosse").innerHTML = out;
  const ab = (v, x) => { app.querySelector(`[data-v=${v}]`).disabled = x; };
  ab("inizio", !via.length); ab("indietro", !via.length); ab("avanti", !figli.length);
}
function comando(v) {
  if (v === "avanti") { if (!cammino().at(-1).k) return; via.push(0); return disegna(true); }
  if (v === "indietro") via.pop();
  if (v === "inizio") via = [];
  if (v === "gira") gira = !gira;
  disegna();
}
app.addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  const d = b.dataset;
  if (d.salta) document.getElementById(d.salta).scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  else if (d.v) comando(d.v);
  else if (d.es) esempio(+d.es);
  else if (d.k) { via.push(+d.k); disegna(true); app.querySelector("[data-v=avanti]:enabled, [data-v=indietro]").focus({ preventScroll: true }); }
  else if (d.via) { via = d.via.split(",").map(Number); disegna(); app.querySelector(".mosse [aria-current]").focus({ preventScroll: true }); }
});
addEventListener("keydown", e => {
  if (!document.getElementById("sc") || e.altKey || e.ctrlKey || e.metaKey) return;
  const v = { ArrowRight: "avanti", ArrowLeft: "indietro", Home: "inizio" }[e.key];
  if (v) { e.preventDefault(); comando(v); }
});
function rotta() {
  const l = lezione(location.hash.slice(2));
  l ? apri(l) : casa();
  scrollTo(0, 0);
}
addEventListener("hashchange", rotta);
rotta();
