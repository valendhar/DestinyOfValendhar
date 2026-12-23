/* The sound of the site, made in the browser: wind in the trees, crickets or dripping water, and a slow plucked melody.
   Nothing is played back from a file, so there is no recording and no licence. window.forestSound.play(night) / .stop() */
(function () {
  let ctx, out, timers = [], playing = false;

  function noise(seconds) {                               // soft brown noise, the body of the wind
    const n = ctx.sampleRate * seconds, b = ctx.createBuffer(1, n, ctx.sampleRate), d = b.getChannelData(0);
    let v = 0;
    for (let i = 0; i < n; i++) { v = (v + (Math.random() * 2 - 1) * .02) / 1.02; d[i] = v * 3.5; }
    for (let i = 0, m = ctx.sampleRate; i < m; i++) d[i] = d[i] * (i / m) + d[n - m + i] * (1 - i / m);   // no click where the loop starts again
    return b;
  }
  function hall(seconds, damp) {                          // the echo of a clearing, or of a stone hall
    const n = ctx.sampleRate * seconds, b = ctx.createBuffer(2, n, ctx.sampleRate);
    for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); let v = 0; for (let i = 0; i < n; i++) { v += (Math.random() * 2 - 1 - v) * damp; d[i] = v * Math.pow(1 - i / n, 2.6); } }
    return b;
  }
  function string(freq) {                                 // one plucked gut string
    const sr = ctx.sampleRate, n = Math.floor(sr * 3.6), b = ctx.createBuffer(1, n, sr), d = b.getChannelData(0), p = Math.round(sr / freq), line = new Float32Array(p);
    let v = 0;
    for (let i = 0; i < p; i++) { v += (Math.random() * 2 - 1 - v) * .42; line[i] = v; }
    for (let i = 0, k = 0; i < n; i++) { const nx = (k + 1) % p; d[i] = line[k] * Math.min(1, (n - i) / 4000); line[k] = (line[k] * .52 + line[nx] * .48) * .9965; k = nx; }
    return b;
  }
  const at = (node, gain, to) => { const g = ctx.createGain(); g.gain.value = gain; node.connect(g).connect(to); return g; };
  const later = (fn, ms) => timers.push(setTimeout(() => { if (playing) fn(); }, ms));

  function build(night) {
    out = ctx.createGain(); out.gain.value = 0;
    const limit = ctx.createDynamicsCompressor(); out.connect(limit).connect(ctx.destination);
    const echo = ctx.createConvolver(); echo.buffer = night ? hall(4.2, .16) : hall(2.4, .3); at(echo, night ? .9 : .6, out);

    const wind = ctx.createBufferSource(); wind.buffer = noise(9); wind.loop = true;
    const lp = ctx.createBiquadFilter(); lp.type = "lowpass"; lp.frequency.value = night ? 240 : 520;
    const gust = ctx.createOscillator(), depth = ctx.createGain(); gust.frequency.value = .07; depth.gain.value = night ? 90 : 260; gust.connect(depth).connect(lp.frequency); gust.start();
    wind.connect(lp); at(lp, night ? .55 : .42, out); wind.start();

    // crickets in the grass, or a drop of water under the hill
    const cricket = () => {
      const pan = ctx.createStereoPanner(); pan.pan.value = Math.random() * 1.6 - .8; at(pan, .011 + Math.random() * .01, out);
      const f = 3900 + Math.random() * 700, n = 3 + Math.floor(Math.random() * 4);
      for (let i = 0; i < n; i++) {
        const o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime + i * .075; o.frequency.value = f; g.gain.value = 0;
        g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(1, t + .012); g.gain.linearRampToValueAtTime(0, t + .05); o.connect(g).connect(pan); o.start(t); o.stop(t + .06);
      }
      later(cricket, 500 + Math.random() * 2400);
    };
    const drop = () => {
      const o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime, f = 900 + Math.random() * 700;
      o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(f * 1.7, t + .06);
      g.gain.setValueAtTime(.05, t); g.gain.exponentialRampToValueAtTime(.0005, t + .14); o.connect(g); g.connect(echo); g.connect(out); o.start(t); o.stop(t + .16);
      later(drop, 2500 + Math.random() * 6000);
    };
    later(night ? drop : cricket, 1200);

    // the melody: short phrases in the old Dorian mode on D, with long rests between them; under the hill lower and slower
    const scale = [0, 2, 3, 5, 7, 9, 10, 12, 14, 15], root = night ? 73.42 : 146.83, made = {};
    const pluck = (step, vol, when) => {
      const f = root * Math.pow(2, step / 12); made[step] = made[step] || string(f);
      const s = ctx.createBufferSource(), pan = ctx.createStereoPanner(); s.buffer = made[step]; pan.pan.value = (step - 7) / 22;
      s.connect(pan); const g = at(pan, vol, out); g.connect(echo); s.start(ctx.currentTime + when);
    };
    let deg = 4;
    const phrase = () => {
      const beat = night ? .95 : .62, notes = 4 + Math.floor(Math.random() * 4); let t = 0;
      pluck([0, 5, 7][Math.floor(Math.random() * 3)] - 12, .3, 0);
      for (let i = 0; i < notes; i++) {
        deg = i === notes - 1 ? [0, 2, 4][Math.floor(Math.random() * 3)] : Math.min(9, Math.max(0, deg + [-2, -1, -1, 1, 1, 2][Math.floor(Math.random() * 6)]));
        pluck(scale[deg], .2 + Math.random() * .08, t); t += beat * [1, 1, .5, 1.5, 2][Math.floor(Math.random() * 5)];
      }
      later(phrase, (t + 3.5 + Math.random() * 5) * 1000);
    };
    later(phrase, 1800);
  }

  window.forestSound = {
    play(night) {
      if (playing) return;
      playing = true;
      if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
      ctx.resume();
      build(night);
      out.gain.setValueAtTime(0, ctx.currentTime); out.gain.linearRampToValueAtTime(.8, ctx.currentTime + 2.5);
    },
    stop() {
      if (!playing) return;
      playing = false; timers.forEach(clearTimeout); timers = [];
      const old = out; old.gain.cancelScheduledValues(ctx.currentTime); old.gain.setValueAtTime(old.gain.value, ctx.currentTime); old.gain.linearRampToValueAtTime(0, ctx.currentTime + .8);
      setTimeout(() => { old.disconnect(); if (!playing) ctx.suspend(); }, 900);
    }
  };
  document.addEventListener("visibilitychange", () => { if (ctx && playing) document.hidden ? ctx.suspend() : ctx.resume(); });
})();
