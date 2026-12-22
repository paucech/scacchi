"use strict";
// Easter egg: una torre telecronista urla quando si sacrifica una torre. Personaggio originale, omaggio al tormentone di GothamChess.
const TORRE_URLANTE = `<svg viewBox="0 0 140 170" aria-hidden="true">
  <path d="M22 168l8-20h80l8 20z" fill="#0f1730"/>
  <path d="M34 150l6-86h60l6 86z" fill="#2b4a94"/>
  <path d="M28 66V26h17v13h16V26h18v13h16V26h17v40z" fill="#3a5fb8"/>
  <path d="M20 78a50 50 0 01100 0" fill="none" stroke="#f5b819" stroke-width="8"/>
  <rect x="11" y="72" width="19" height="33" rx="8" fill="#f5b819"/><rect x="110" y="72" width="19" height="33" rx="8" fill="#f5b819"/>
  <path d="M20 104q4 32 32 33" fill="none" stroke="#f5b819" stroke-width="5"/><circle cx="54" cy="137" r="6" fill="#0f1730"/>
  <circle cx="56" cy="80" r="10" fill="#fff"/><circle cx="84" cy="80" r="10" fill="#fff"/><circle cx="57" cy="78" r="4" fill="#0f1730"/><circle cx="83" cy="78" r="4" fill="#0f1730"/>
  <path d="M43 65l21 6M97 65l-21 6" stroke="#0f1730" stroke-width="5" stroke-linecap="round"/>
  <g class="bocca"><ellipse cx="70" cy="112" rx="17" ry="17" fill="#0f1730"/><ellipse cx="70" cy="121" rx="10" ry="6" fill="#e8553f"/></g></svg>`;
let sorpresaTimer = 0;
function urla() {
  clearTimeout(sorpresaTimer); document.querySelector(".sorpresa")?.remove();
  const d = document.createElement("div"); d.className = "sorpresa"; d.setAttribute("role", "status");
  d.innerHTML = `<p><b aria-label="He sacrifices the rook!">HE SACRIFICES<br>THE R${[..."OOOOO"].map((o, i) => `<i style="--i:${i}">${o}</i>`).join("")}K!</b><small>Omaggio a GothamChess</small></p>${TORRE_URLANTE}`;
  document.body.append(d);
  const t = document.querySelector(".tavolo"); if (t) { t.classList.remove("trema"); t.offsetWidth; t.classList.add("trema"); }
  suona("sorpresa", .3);
  if (memoria.suoni && "speechSynthesis" in window) {
    // voce generica del dispositivo, non un'imitazione
    speechSynthesis.cancel();
    [["He sacrifices", 1.15, 1.2], ["the rook!", .5, 1.6]].forEach(([testo, rate, pitch]) =>
      speechSynthesis.speak(Object.assign(new SpeechSynthesisUtterance(testo), { lang: "en-US", rate, pitch })));
  }
  sorpresaTimer = setTimeout(zitta, 3800);
}
function zitta() {
  clearTimeout(sorpresaTimer); document.querySelector(".sorpresa")?.remove();
  if ("speechSynthesis" in window) speechSynthesis.cancel();
}
// segreto: tre tocchi veloci su una torre qualsiasi
let tocchi = [];
app.addEventListener("click", e => {
  const p = e.target.closest("#sc .pz");
  if (!p || p.tipo.toLowerCase() !== "r") { tocchi = []; return; }
  tocchi = [...tocchi, e.timeStamp].filter(t => e.timeStamp - t < 1200);
  if (tocchi.length === 3) { tocchi = []; urla(); }
});
