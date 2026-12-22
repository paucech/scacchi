"use strict";
// Suoni sintetizzati al momento: nessun file da scaricare.
function colpo(ctx, t, forza = 1, tono = 1) {
  // legno: un soffio di rumore filtrato più una nota bassa che si spegne subito
  const n = Math.round(ctx.sampleRate * .05), b = ctx.createBuffer(1, n, ctx.sampleRate), d = b.getChannelData(0);
  for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / n) ** 4;
  const r = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain();
  r.buffer = b; f.type = "bandpass"; f.frequency.value = 1500 * tono; f.Q.value = 1.1; g.gain.value = .55 * forza;
  r.connect(f).connect(g).connect(ctx.destination); r.start(t);
  nota(ctx, t, 210 * tono, .09, .38 * forza, 95 * tono);
}
function nota(ctx, t, hz, durata, forza, fine = hz, tipo = "sine") {
  const o = ctx.createOscillator(), g = ctx.createGain();
  o.type = tipo; o.frequency.setValueAtTime(hz, t); o.frequency.exponentialRampToValueAtTime(fine, t + durata);
  g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(forza, t + .006); g.gain.exponentialRampToValueAtTime(.0001, t + durata);
  o.connect(g).connect(ctx.destination); o.start(t); o.stop(t + durata + .02);
}
const SUONI = {
  mossa: (c, t) => colpo(c, t),
  indietro: (c, t) => colpo(c, t, .45, .85),
  cattura: (c, t) => { colpo(c, t, .8, 1.5); colpo(c, t + .06, 1, .9); },
  arrocco: (c, t) => { colpo(c, t, .8); colpo(c, t + .12, .9, 1.12); },
  scacco: (c, t) => { colpo(c, t); nota(c, t + .05, 740, .35, .1); nota(c, t + .05, 1110, .28, .05); },
  matto: (c, t) => { colpo(c, t); [392, 523, 659, 784].forEach((hz, i) => nota(c, t + .12 + i * .1, hz, .6, .1, hz, "triangle")); colpo(c, t + .62, .9, .6); },
  promozione: (c, t) => { colpo(c, t); [523, 659, 988].forEach((hz, i) => nota(c, t + .08 + i * .08, hz, .3, .09, hz, "triangle")); },
  gira: (c, t) => { colpo(c, t, .3, 1.3); colpo(c, t + .09, .3, 1.1); },
  finita: (c, t) => { nota(c, t, 587, .25, .09, 587, "triangle"); nota(c, t + .12, 880, .4, .09, 880, "triangle"); }
};
let audio;
function suona(tipo, ritardo = 0) {
  if (!memoria.suoni || !(window.AudioContext || window.webkitAudioContext)) return;
  audio ||= new (window.AudioContext || window.webkitAudioContext)();
  audio.resume();           // i browser lo tengono sospeso fino al primo tocco
  SUONI[tipo](audio, audio.currentTime + .01 + ritardo);
}
