"use strict";
// Colpi di legno registrati (campioni.js) più qualche nota, con un po' di riverbero da stanza.
const FREQ_CAMPIONI = 22050;
function scena(ctx) {
  const buffer = {};
  for (const k in CAMPIONI) {
    const b = Uint8Array.from(atob(CAMPIONI[k]), c => c.charCodeAt(0)), v = new DataView(b.buffer), n = b.length / 2;
    buffer[k] = ctx.createBuffer(1, n, FREQ_CAMPIONI);
    const d = buffer[k].getChannelData(0); for (let i = 0; i < n; i++) d[i] = v.getInt16(i * 2, true) / 32768;
  }
  const uscita = ctx.createGain(), stanza = ctx.createConvolver(), umido = ctx.createGain(), n = Math.round(ctx.sampleRate * .7);
  const eco = ctx.createBuffer(2, n, ctx.sampleRate);
  for (const c of [0, 1]) { const d = eco.getChannelData(c); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-i / (ctx.sampleRate * .11)); }
  stanza.buffer = eco; umido.gain.value = .5; uscita.gain.value = .85;
  stanza.connect(umido).connect(uscita); uscita.connect(ctx.destination);
  const verso = (g, riverbero) => { const r = ctx.createGain(); r.gain.value = riverbero; g.connect(uscita); g.connect(r).connect(stanza); };
  const ultimo = {};
  return {
    // mai lo stesso campione due volte di fila, e un'altezza sempre un po' diversa: come un pezzo vero
    legno(t, forza = 1, altezza = 1, tipo = "legno") {
      const nomi = Object.keys(buffer).filter(k => k.startsWith(tipo) && (k !== ultimo[tipo] || k === tipo));
      const k = ultimo[tipo] = nomi[Math.floor(Math.random() * nomi.length)], s = ctx.createBufferSource(), g = ctx.createGain();
      s.buffer = buffer[k]; s.playbackRate.value = altezza * (.97 + Math.random() * .06); g.gain.value = forza * .7;
      s.connect(g); verso(g, .35); s.start(t);
    },
    nota(t, hz, durata = .9, forza = .12) {
      // campanella morbida: fondamentale più due armonici che si spengono prima
      [[1, 1, 1], [2, .35, .6], [3.01, .16, .35]].forEach(([m, f, d]) => {
        const o = ctx.createOscillator(), g = ctx.createGain();
        o.frequency.value = hz * m; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(forza * f, t + .008);
        g.gain.exponentialRampToValueAtTime(.0001, t + durata * d); o.connect(g); verso(g, .8); o.start(t); o.stop(t + durata * d + .02);
      });
    }
  };
}
const SUONI = {
  mossa: (s, t, a) => s.legno(t, .9, a),
  indietro: (s, t, a) => s.legno(t, .4, a * .92),
  cattura: (s, t, a) => { s.legno(t, .9, 1.05, "tavola"); s.legno(t + .012, .55, 1.25); s.legno(t + .085, .7, a); },
  arrocco: (s, t) => { s.legno(t, .85, .9); s.legno(t + .15, .95, 1.02); },
  scacco: (s, t, a) => { s.legno(t, 1, a); s.nota(t + .05, 659, .8, .11); s.nota(t + .14, 988, .9, .09); },
  matto: (s, t, a) => { s.legno(t, 1, a); s.legno(t + .5, 1, .8, "pesante"); s.legno(t + .62, .4, .9, "pesante"); [523, 659, 784, 1047].forEach((hz, i) => s.nota(t + .75 + i * .09, hz, 1.4, .1)); },
  promozione: (s, t) => { s.legno(t, .9, 1.1); [659, 831, 988, 1319].forEach((hz, i) => s.nota(t + .1 + i * .07, hz, .9, .08)); },
  sorpresa: (s, t) => { [0, .13, .26].forEach((d, i) => s.legno(t + d, .7 + i * .15, 1 - i * .1, "pesante")); [392, 523, 784].forEach(hz => s.nota(t + .4, hz, 1.1, .1)); },
  gira: (s, t) => { s.legno(t, .3, 1.2); s.legno(t + .1, .35, 1.05); },
  finita: (s, t) => { s.nota(t, 784, .7, .14); s.nota(t + .13, 1175, 1.1, .13); }
};
// i pezzi grandi suonano più gravi, i pedoni più leggeri
const ALTEZZA = { R: .84, D: .88, T: .93, A: 1.02, C: 1.05 };
let audio, palco;
function suona(tipo, ritardo = 0, mossa = "") {
  if (!memoria.suoni) return;
  try {
    if (!audio) { audio = new (window.AudioContext || window.webkitAudioContext)(); palco = scena(audio); }
    audio.resume();           // i browser lo tengono sospeso fino al primo tocco
    SUONI[tipo](palco, audio.currentTime + .01 + ritardo, ALTEZZA[mossa[0]] || (mossa && mossa[0] !== "O" ? 1.16 : 1));
  } catch { /* senza audio la lezione deve funzionare lo stesso */ }
}
