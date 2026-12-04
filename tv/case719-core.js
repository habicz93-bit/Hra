/*
 * PŘÍPAD 719 – sdílené jádro TV modulu (veřejná obrazovka + režie)
 * ------------------------------------------------------------------
 * Obsahuje POUZE veřejná data. Správný pachatel zde NENÍ – zná ho jen režie
 * (rezie.html) a na obrazovku ho pošle až v kroku odhalení.
 *
 * Synchronizace: BroadcastChannel 'case719' + localStorage 'case719.public'
 * (obě okna musí běžet ve stejném prohlížeči na stejném počítači – typicky
 *  notebook režie + projektor jako rozšířená plocha).
 */
(function (global) {
  'use strict';

  const CHANNEL = 'case719';
  const KEY_PUBLIC = 'case719.public';

  const CASE = {
    title: 'PŘÍPAD 719',
    show: 'Máme rádi Kapitol · Vánoční speciál 2026',
    prize: { points: 3000, territory: 'OZ 719' },
    victim: {
      name: 'Viktor Lánský', age: 61, img: 'img/viktor-lansky.svg',
      role: 'zakladatel Lánský Capital a.s.',
      facts: [
        ['Místo', 'Grandhotel Aurelius · salonek „Zimní zahrada“'],
        ['Datum', 'sobota 12. prosince 2026'],
        ['Přípitek', '22:46'],
        ['Kolaps', '22:53'],
        ['Příčina', 'otrava jedem ve sklenici whisky'],
      ],
      text: 'Na vánočním večírku k 30. výročí firmy připil zakladatel Viktor Lánský „na dalších třicet let“. O sedm minut později byl mrtvý. Laboratoř potvrdila jed. Podezřelí jsou čtyři – a každý z nich měl důvod.'
    },
    suspects: [
      { id: 'A', name: 'Klára Lánská', role: 'manželka', img: 'img/klara-lanska.svg' },
      { id: 'B', name: 'Ing. Daniel Kovář', role: 'obchodní ředitel', img: 'img/daniel-kovar.svg' },
      { id: 'C', name: 'MUDr. Richard Holan', role: 'lékař, přítel rodiny', img: 'img/richard-holan.svg' },
      { id: 'D', name: 'Lucie Marková', role: 'asistentka, organizátorka', img: 'img/lucie-markova.svg' },
    ],
  };

  /* Výchozí veřejný stav. Režie je jediný zapisovatel. */
  function initialState() {
    return {
      v: 1,
      phase: 'intro',           // intro | case | investigation | closed | reveal | winner
      round: 1,                 // 1 = hlavní kolo, 2–3 = rozstřel
      timer: { duration: 600000, remaining: 600000, running: false, endsAt: 0 },
      teams: [
        { name: 'TÝM 1', status: 'investigating', submittedAt: null, order: null },
        { name: 'TÝM 2', status: 'investigating', submittedAt: null, order: null },
      ],
      clue: null,               // { tag, title, text } – dodatečná indicie na obrazovce
      reveal: { step: 0, eliminated: [], culprit: null, answers: null },
      winner: null,             // { team: 0|1, name }
      sound: 0,                 // čítač – zvýšení = přehrát efekt
      soundName: null,
      updated: 0,
    };
  }

  function remaining(timer, now) {
    if (!timer.running) return Math.max(0, timer.remaining);
    return Math.max(0, timer.endsAt - (now || Date.now()));
  }

  function fmt(ms) {
    const s = Math.ceil(ms / 1000);
    const m = Math.floor(s / 60);
    return String(m).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0');
  }

  /* ---- synchronizace ---- */
  function createBus(onState) {
    let bc = null;
    try { bc = new BroadcastChannel(CHANNEL); } catch (e) { /* starší prohlížeč */ }
    if (bc && onState) bc.onmessage = (ev) => { if (ev.data && ev.data.type === 'state') onState(ev.data.state); };
    if (onState) {
      global.addEventListener('storage', (ev) => {
        if (ev.key === KEY_PUBLIC && ev.newValue) { try { onState(JSON.parse(ev.newValue)); } catch (e) {} }
      });
    }
    return {
      publish(state) {
        state.updated = Date.now();
        try { localStorage.setItem(KEY_PUBLIC, JSON.stringify(state)); } catch (e) {}
        if (bc) bc.postMessage({ type: 'state', state });
      },
      load() {
        try { const s = localStorage.getItem(KEY_PUBLIC); return s ? JSON.parse(s) : null; } catch (e) { return null; }
      },
      ping() { if (bc) bc.postMessage({ type: 'hello' }); },
    };
  }

  /* ---- zvuky (WebAudio, bez souborů) ---- */
  let actx = null;
  function audio() {
    if (!actx) { try { actx = new (global.AudioContext || global.webkitAudioContext)(); } catch (e) { return null; } }
    if (actx.state === 'suspended') actx.resume();
    return actx;
  }
  function tone(freq, dur, type, gain, when) {
    const a = audio(); if (!a) return;
    const t = a.currentTime + (when || 0);
    const o = a.createOscillator(), g = a.createGain();
    o.type = type || 'sine'; o.frequency.setValueAtTime(freq, t);
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(gain || 0.3, t + 0.02);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g).connect(a.destination); o.start(t); o.stop(t + dur + 0.05);
  }
  const SFX = {
    tick() { tone(880, 0.12, 'square', 0.12); },
    gong() { [110, 165, 220, 277].forEach((f, i) => tone(f, 3.2, 'sine', 0.25 / (i + 1))); },
    hit() { tone(70, 0.9, 'sawtooth', 0.25); tone(140, 0.6, 'triangle', 0.2); },
    reveal() { [196, 233, 294, 392].forEach((f, i) => tone(f, 1.6, 'triangle', 0.18, i * 0.18)); },
    win() { [392, 494, 587, 784, 988].forEach((f, i) => tone(f, 0.9, 'triangle', 0.2, i * 0.14)); },
    submit() { tone(660, 0.18, 'sine', 0.25); tone(990, 0.3, 'sine', 0.2, 0.15); },
  };

  global.Case719 = { CASE, initialState, remaining, fmt, createBus, SFX, audio, KEY_PUBLIC };
})(window);
