/* Navigation (disclosure pattern), mobile menu, lightbox */
(function () {
  const desktop = window.matchMedia("(min-width: 941px)");
  const nav = document.getElementById("main-nav");
  const menuBtn = document.querySelector(".menu-toggle");

  function setOpen(btn, open) {
    const sub = document.getElementById(btn.getAttribute("aria-controls"));
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    if (sub) sub.classList.toggle("open", open);
    if (!open && sub) sub.querySelectorAll(".sub-toggle").forEach(b => setOpen(b, false));
  }

  function closeSiblings(btn) {
    const li = btn.closest(".nav-item");
    const list = li.parentElement;
    list.querySelectorAll(":scope > .nav-item > .nav-row > .sub-toggle").forEach(b => {
      if (b !== btn) setOpen(b, false);
    });
  }

  function closeAll() {
    document.querySelectorAll(".sub-toggle").forEach(b => setOpen(b, false));
  }

  document.querySelectorAll(".sub-toggle").forEach(btn => {
    btn.addEventListener("click", e => {
      e.stopPropagation();
      const open = btn.getAttribute("aria-expanded") !== "true";
      closeSiblings(btn);
      setOpen(btn, open);
    });
  });

  // On mobile, start with the branch that contains the current page opened
  function openCurrentBranch() {
    if (desktop.matches) return;
    document.querySelectorAll(".nav-item.has-sub.is-active > .nav-row > .sub-toggle").forEach(b => setOpen(b, true));
  }

  // With a mouse the panel opens by itself after a short rest on the entry, and closes when the mouse leaves; the arrow button
  // stays for keyboard and touch.
  if (window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    let timer = 0;
    document.querySelectorAll(".nav-item.has-sub").forEach(li => {
      const btn = li.querySelector(".sub-toggle");
      li.addEventListener("pointerenter", () => {
        if (!desktop.matches) return;
        clearTimeout(timer);
        const any = document.querySelector('.sub-toggle[aria-expanded="true"]');
        timer = setTimeout(() => { closeSiblings(btn); setOpen(btn, true); }, any ? 60 : 160);
      });
      li.addEventListener("pointerleave", () => {
        if (!desktop.matches) return;
        clearTimeout(timer);
        timer = setTimeout(closeAll, 260);
      });
    });
  }

  document.addEventListener("click", e => {
    if (desktop.matches && !e.target.closest(".main-nav")) closeAll();
  });

  document.addEventListener("keydown", e => {
    if (e.key !== "Escape") return;
    const openBtn = [...document.querySelectorAll('.sub-toggle[aria-expanded="true"]')].pop();
    if (openBtn) { setOpen(openBtn, false); openBtn.focus(); return; }
    if (menuBtn && menuBtn.getAttribute("aria-expanded") === "true") { toggleMenu(false); menuBtn.focus(); }
  });

  nav && nav.addEventListener("focusout", e => {
    if (desktop.matches && !nav.contains(e.relatedTarget)) closeAll();
  });

  function toggleMenu(open) {
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    nav.classList.toggle("open", open);
    document.body.classList.toggle("menu-open", open);
    if (open) openCurrentBranch(); else closeAll();
  }
  menuBtn && menuBtn.addEventListener("click", () => toggleMenu(menuBtn.getAttribute("aria-expanded") !== "true"));
  desktop.addEventListener("change", () => { closeAll(); if (menuBtn) toggleMenu(false); });

  const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---------------- home: the road lights up as far as you have walked it
  const way = document.querySelector(".trail-way");
  if (way && !calm) {
    const stops = [...way.querySelectorAll(".waypoint")];
    let due = false;
    const light = () => {
      due = false;
      const r = way.getBoundingClientRect(), y = innerHeight * 0.62 - r.top;
      way.style.setProperty("--lit", Math.min(1, Math.max(0, y / r.height)).toFixed(3));
      stops.forEach(li => li.classList.toggle("lit", li.offsetTop + 10 < y));
    };
    const ask = () => { if (!due) { due = true; requestAnimationFrame(light); } };
    addEventListener("scroll", ask, { passive: true });
    addEventListener("resize", ask);
    light();
  } else if (way) way.querySelectorAll(".waypoint").forEach(li => li.classList.add("lit"));

  // ---------------- discovered places: counted only after the visitor has asked for it, kept only in this browser, never sent
  // anywhere. "Stop" deletes the list. (The old key vd-found was filled without asking, so it is removed.)
  const found = document.querySelector(".found");
  if (found) {
    const KEY = "vd-places", d = found.dataset, places = JSON.parse(d.places);
    const row = found.querySelector(".found-row"), text = found.querySelector(".found-text"), btn = found.querySelector(".found-btn");
    const menu = document.querySelectorAll(".m-list a[data-place]");
    let seen = null;                                      // null: not counting
    try { localStorage.removeItem("vd-found"); seen = JSON.parse(localStorage.getItem(KEY)); } catch (e) { /* storage blocked */ }
    if (!Array.isArray(seen)) seen = null;
    const show = () => {
      const small = document.createElement("small"), have = new Set(seen || []);
      if (seen && !have.has(d.place) && places.some(([p]) => p === d.place)) {
        seen.push(d.place); have.add(d.place);
        try { localStorage.setItem(KEY, JSON.stringify(seen)); } catch (e) { /* counts this page only */ }
      }
      row.textContent = "";
      row.hidden = !seen;
      if (seen) {
        places.forEach(([p, url, name]) => {
          const li = document.createElement("li");
          li.title = name;
          if (have.has(p)) li.className = p === d.place ? "is-here" : "is-found";
          row.appendChild(li);
        });
        text.textContent = d.text.replace("{n}", places.filter(([p]) => have.has(p)).length).replace("{total}", places.length);
        const next = places.find(([p]) => !have.has(p));
        if (next) {
          small.append(d.next + " ");
          const a = document.createElement("a"); a.href = next[1]; a.textContent = next[2]; small.appendChild(a);
        } else small.textContent = d.all;
      } else {
        text.textContent = d.ask.replace("{total}", places.length);
        small.textContent = d.askNote;
      }
      text.appendChild(small);
      btn.textContent = seen ? d.stop : d.start;
      btn.classList.toggle("is-stop", !!seen);
      menu.forEach(a => a.classList.toggle("is-found", have.has(a.dataset.place)));
    };
    btn.addEventListener("click", () => {
      seen = seen ? null : [];
      if (!seen) try { localStorage.removeItem(KEY); } catch (e) { /* nothing was kept */ }
      show();
    });
    show();
    found.hidden = false;
  }

  // ---------------- party menus: the amber cursor goes to the face pointed at, the card below shows who it is
  document.querySelectorAll(".party").forEach(menu => {
    const links = [...menu.querySelectorAll(".party-row a")], cursor = menu.querySelector(".party-cursor"), card = menu.querySelector(".party-card");
    if (!links.length) return;
    let current = links[0];
    const place = () => {
      const m = menu.getBoundingClientRect(), r = current.querySelector(".fig").getBoundingClientRect();
      cursor.style.transform = `translate(${r.left - m.left + r.width / 2 - 9}px, ${r.top - m.top - 16}px)`;
    };
    const pick = a => {
      if (a === current && card.childElementCount) return;
      current.removeAttribute("aria-current"); current = a; a.setAttribute("aria-current", "true");
      const li = a.parentElement;
      card.style.setProperty("--tint", li.style.getPropertyValue("--tint"));
      card.innerHTML = li.querySelector(".party-info").innerHTML;
      place();
    };
    links.forEach(a => { a.addEventListener("pointerenter", () => pick(a)); a.addEventListener("focus", () => pick(a)); });
    menu.classList.add("is-live");
    card.innerHTML = ""; pick(current); card.style.setProperty("--tint", current.parentElement.style.getPropertyValue("--tint"));
    card.innerHTML = current.parentElement.querySelector(".party-info").innerHTML; place();
    new ResizeObserver(place).observe(menu);
  });

  // ---------------- dialogue windows: the line writes itself once when it comes into view; a click shows it all at once
  const dialogs = document.querySelectorAll(".dialog");
  if (dialogs.length && !calm && "IntersectionObserver" in window) {
    const split = el => {   // every letter its own span, so the text keeps its place and screen readers read it whole
      const out = [];
      el.childNodes.forEach(n => {
        if (n.nodeType === 3) {
          const f = document.createDocumentFragment();
          for (const c of n.textContent) { const s = document.createElement("span"); s.className = "ch"; s.textContent = c; f.appendChild(s); out.push(s); }
          n.replaceWith(f);
        } else if (n.nodeType === 1) out.push(...split(n));
      });
      return out;
    };
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      io.unobserve(e.target);
      const d = e.target, chars = d._chars;
      const step = Math.max(8, Math.min(26, 2200 / chars.length));   // never longer than about two seconds
      let i = 0, timer;
      const finish = () => { clearInterval(timer); chars.forEach(c => c.classList.add("on")); d.classList.remove("is-typing"); };
      d.addEventListener("click", finish, { once: true });
      timer = setInterval(() => { if (i >= chars.length) return finish(); chars[i++].classList.add("on"); }, step);
    }), { threshold: .6 });
    dialogs.forEach(d => {
      const r = d.getBoundingClientRect();
      if (r.top < innerHeight && r.bottom > 0) return;   // already on screen when the page opens: leave it standing
      d._chars = split(d.querySelector(".dialog-line p")); d.classList.add("is-typing"); io.observe(d);
    });
  }

  // ---------------- Christmas 2026: snow over the hero picture, three depths; off for reduced motion. Remove after 6 Jan 2027.
  const xmasArt = document.documentElement.classList.contains("is-xmas") && document.querySelector(".hero-art");
  if (xmasArt && !calm) {
    const c = document.createElement("canvas"), g = c.getContext("2d");
    c.className = "xmas-snow"; c.setAttribute("aria-hidden", "true"); xmasArt.appendChild(c);
    const sprite = soft => {   // one round flake, soft for the near ones
      const s = document.createElement("canvas"); s.width = s.height = 64;
      const x = s.getContext("2d"), r = x.createRadialGradient(32, 32, 0, 32, 32, 32);
      r.addColorStop(0, "rgba(255,255,255,1)"); r.addColorStop(soft ? .25 : .5, "rgba(240,246,255,.85)"); r.addColorStop(1, "rgba(230,238,255,0)");
      x.fillStyle = r; x.fillRect(0, 0, 64, 64); return s;
    };
    const crisp = sprite(false), blur = sprite(true);
    const LAYERS = [   // share of flakes, radius, fall speed (px/s), opacity, sway
      { p: .6, r: [1.2, 2.2], v: [16, 30], a: [.45, .7], w: 10 },
      { p: .31, r: [2.4, 3.8], v: [34, 58], a: [.7, .9], w: 18 },
      { p: .09, r: [5.5, 9], v: [72, 110], a: [.55, .8], w: 30, soft: true },
    ];
    const rnd = ([lo, hi]) => lo + Math.random() * (hi - lo);
    let W = 0, H = 0, flakes = [], run = false, seen = true, last = 0;
    const make = (L, top) => ({ L, x: Math.random() * W, y: top ? -10 : Math.random() * H, r: rnd(L.r), v: rnd(L.v), a: rnd(L.a), ph: Math.random() * 6.28, f: .4 + Math.random() * .8 });
    const size = () => {
      const d = Math.min(2, devicePixelRatio || 1), b = xmasArt.getBoundingClientRect();
      W = b.width; H = b.height; c.width = W * d; c.height = H * d; g.setTransform(d, 0, 0, d, 0, 0);
      const n = Math.round(Math.min(150, Math.max(45, W * H / 9000)));
      flakes = []; LAYERS.forEach(L => { for (let i = 0; i < n * L.p; i++) flakes.push(make(L, false)); });
    };
    const frame = now => {
      if (!run) return;
      const dt = Math.min(.05, (now - (last || now)) / 1000), t = now / 1000; last = now;
      g.clearRect(0, 0, W, H);
      for (const k of flakes) {
        k.y += k.v * dt; k.x += (Math.sin(t * k.f + k.ph) * k.L.w + 6) * dt;
        if (k.y > H + 10) Object.assign(k, make(k.L, true));
        if (k.x > W + 10) k.x = -10;
        g.globalAlpha = k.a; const s = k.r * 2; g.drawImage(k.L.soft ? blur : crisp, k.x - k.r, k.y - k.r, s, s);
      }
      requestAnimationFrame(frame);
    };
    const go = () => { const want = seen && !document.hidden; if (want && !run) { run = true; last = 0; requestAnimationFrame(frame); } else if (!want) run = false; };
    size(); addEventListener("resize", size);
    document.addEventListener("visibilitychange", go);
    if ("IntersectionObserver" in window) new IntersectionObserver(es => { seen = es[es.length - 1].isIntersecting; go(); }).observe(xmasArt); else go();
  }

  // ---------------- fireflies at the edge of the wood: a few warm lights per picture, drawn only while it is on screen
  if (!calm && "IntersectionObserver" in window) {
    const night = document.body.classList.contains("is-night");
    document.querySelectorAll(".hero-stage .wood, .page-banner .wood, .scene-pic .wood").forEach(wood => {
      const c = document.createElement("canvas"), g = c.getContext("2d");
      wood.appendChild(c);
      const glow = document.createElement("canvas"); glow.width = glow.height = 48;
      const gg = glow.getContext("2d"), grad = gg.createRadialGradient(24, 24, 0, 24, 24, 24);
      const rgb = night ? "150,225,235" : "255,214,120";
      grad.addColorStop(0, "rgba(255,255,240,1)"); grad.addColorStop(.12, `rgba(${rgb},.95)`);
      grad.addColorStop(.4, `rgba(${rgb},.28)`); grad.addColorStop(1, `rgba(${rgb},0)`);
      gg.fillStyle = grad; gg.fillRect(0, 0, 48, 48);
      let w = 0, h = 0, run = 0, seen = false, flies = [];
      const size = () => {
        const d = Math.min(2, devicePixelRatio || 1);
        w = c.clientWidth; h = c.clientHeight; c.width = w * d; c.height = h * d; g.setTransform(d, 0, 0, d, 0, 0);
        const n = Math.round(Math.min(26, 8 + w / 70));
        flies = Array.from({ length: n }, () => ({ x: Math.random() * w, y: h * (.35 + Math.random() * .6), r: 5 + Math.random() * 8,
          a: Math.random() * 6.3, b: Math.random() * 6.3, s: .12 + Math.random() * .3, k: .5 + Math.random() * .9 }));
      };
      const frame = t => {
        g.clearRect(0, 0, w, h);
        for (const f of flies) {
          const T = t / 1000 * f.s;
          const x = f.x + Math.sin(T + f.a) * 46 + Math.sin(T * 2.3 + f.b) * 14, y = f.y + Math.cos(T * 1.3 + f.b) * 22;
          const on = Math.max(0, Math.sin(t / 1000 * f.k + f.a));
          if (on < .02) continue;
          g.globalAlpha = on * on * .95;
          g.drawImage(glow, x - f.r, y - f.r, f.r * 2, f.r * 2);
        }
        run = seen && !document.hidden ? requestAnimationFrame(frame) : 0;
      };
      const go = () => { if (seen && !run && !document.hidden) run = requestAnimationFrame(frame); };
      size(); addEventListener("resize", size);
      document.addEventListener("visibilitychange", go);
      new IntersectionObserver(es => { seen = es[es.length - 1].isIntersecting; go(); }).observe(wood);
    });
  }

  // ---------------- back to the top, once there is something to go back over
  const up = document.querySelector(".to-top");
  if (up) {
    const show = () => up.classList.toggle("show", scrollY > innerHeight * 2);
    addEventListener("scroll", show, { passive: true }); show();
    up.addEventListener("click", e => { e.preventDefault(); scrollTo({ top: 0, behavior: calm ? "auto" : "smooth" }); });
  }

  // ---------------- music: the main title theme, quietly. Silent until the visitor turns it on; the choice is remembered in this
  // browser, and the file loads only then. From page to page it goes on where it was (kept until the tab is closed).
  // The file itself is quiet (about -28 LUFS), because iPhones ignore the volume set here.
  const snd = document.querySelector(".sound-toggle");
  if (snd) {
    const VOLUME = 1, AT = "music-at";
    const keep = v => { try { localStorage.setItem("site-music", v); localStorage.removeItem("forest-sound"); } catch (e) { /* not kept */ } };
    const wanted = () => { try { return localStorage.getItem("site-music") === "on"; } catch (e) { return false; } };
    const isOn = () => snd.getAttribute("aria-pressed") === "true";
    const label = on => {
      snd.setAttribute("aria-pressed", on ? "true" : "false");
      snd.title = on ? snd.dataset.off : snd.dataset.on;
      snd.setAttribute("aria-label", snd.title);
    };
    let music = null, fading = 0, away = false;       // away: another tab or app is in front, the music waits
    const mark = () => { if (music && music.currentTime) try { sessionStorage.setItem(AT, music.currentTime.toFixed(2)); } catch (e) { /* starts from the beginning */ } };
    const fade = (to, ms, then) => {
      clearInterval(fading);
      const from = music.volume, t0 = performance.now();
      fading = setInterval(() => {
        const k = Math.min(1, (performance.now() - t0) / ms);
        music.volume = Math.min(1, Math.max(0, from + (to - from) * k));
        if (k === 1) { clearInterval(fading); if (then) then(); }
      }, 40);
    };
    const start = () => {
      if (!music) {
        music = new Audio(snd.dataset.src);
        music.addEventListener("ended", () => setTimeout(() => {      // it rings out, rests three seconds and begins again
          if (!isOn() || !music.paused) return;
          music.currentTime = 0;
          if (document.hidden) away = true; else start().catch(() => {});
        }, 3000));
        music.volume = 0;
        let at = 0;
        try { at = parseFloat(sessionStorage.getItem(AT)) || 0; } catch (e) { /* from the beginning */ }
        if (at) music.addEventListener("loadedmetadata", () => { if (at < music.duration - 1) music.currentTime = at; }, { once: true });
        setInterval(() => { if (!music.paused) mark(); }, 2000);
      }
      return music.play().then(() => { if (isOn()) fade(VOLUME, 1800); else music.pause(); });
    };
    const stop = () => { if (music) { mark(); fade(0, 600, () => music.pause()); } };
    snd.addEventListener("click", () => {
      const on = !isOn();
      label(on); keep(on ? "on" : "off");
      if (on) start().catch(() => label(false)); else stop();
    });
    if (wanted()) {               // some browsers allow sound on a new page only after a click or key: then it starts with the first one
      label(true);
      start().catch(() => {
        const first = e => {
          removeEventListener("pointerdown", first); removeEventListener("keydown", first);
          if (!(e.target.closest && e.target.closest(".sound-toggle")) && isOn()) start().catch(() => {});
        };
        addEventListener("pointerdown", first); addEventListener("keydown", first);
      });
    }
    addEventListener("pagehide", mark);
    document.addEventListener("visibilitychange", () => {
      if (document.hidden) { if (music && !music.paused) { away = true; mark(); music.pause(); } }
      else if (away) { away = false; if (isOn()) start().catch(() => {}); }
    });
    // a video has its own sound: the music is silent while one plays and comes back afterwards
    let hushed = false;
    const hush = () => { if (isOn()) { hushed = true; label(false); stop(); } };
    const back = () => { if (hushed) { hushed = false; label(true); start().catch(() => {}); } };
    document.querySelectorAll("video").forEach(v => {
      v.addEventListener("play", () => { document.querySelectorAll("video").forEach(o => { if (o !== v) o.pause(); }); hush(); });
      const over = () => { if (![...document.querySelectorAll("video")].some(o => !o.paused && !o.ended)) back(); };
      v.addEventListener("pause", over); v.addEventListener("ended", over);
    });
    document.addEventListener("devlog-video", e => { if (e.detail) hush(); else back(); });
  }

  // ---------------- story reader: progress bar, text size, paper/night (remembered in this browser)
  const reader = document.querySelector("[data-reader]");
  if (reader) {
    const store = {
      get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
      set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* storage blocked: settings just aren't kept */ } }
    };
    const sizes = [1.06, 1.14, 1.24, 1.36, 1.5];
    let size = parseInt(store.get("reader-size"), 10);
    if (isNaN(size) || size < 0 || size >= sizes.length) size = 2;
    const themeBtn = reader.querySelector("[data-theme-toggle]");
    const applySize = () => reader.style.setProperty("--size", sizes[size] + "rem");
    const applyTheme = night => {
      reader.dataset.theme = night ? "night" : "paper";
      if (themeBtn) {
        themeBtn.setAttribute("aria-pressed", night ? "true" : "false");
        themeBtn.textContent = night ? (document.documentElement.lang === "de" ? "Papier" : "Paper")
                                     : (document.documentElement.lang === "de" ? "Nacht" : "Night");
      }
    };
    if (store.get("reader-size") !== null) applySize();
    applyTheme(store.get("reader-theme") === "night");
    reader.querySelectorAll("[data-size]").forEach(b => b.addEventListener("click", () => {
      size = Math.min(sizes.length - 1, Math.max(0, size + parseInt(b.dataset.size, 10)));
      applySize(); store.set("reader-size", String(size));
    }));
    themeBtn && themeBtn.addEventListener("click", () => {
      const night = reader.dataset.theme !== "night";
      applyTheme(night); store.set("reader-theme", night ? "night" : "paper");
    });
    const bar = document.querySelector(".reader-progress span");
    const text = reader.querySelector(".reader-text");
    const onScroll = () => {
      if (!bar || !text) return;
      const r = text.getBoundingClientRect();
      const done = Math.min(1, Math.max(0, (innerHeight * 0.6 - r.top) / r.height));
      bar.style.width = (done * 100).toFixed(1) + "%";
    };
    addEventListener("scroll", onScroll, { passive: true });
    addEventListener("resize", onScroll);
    onScroll();
  }

  // ---------------- section tabs: on a narrow screen the row scrolls; bring the current page into view, and drop the
  // edge fade once the last tab is showing
  const stList = document.querySelector(".st-list");
  if (stList) {
    const cur = stList.querySelector('[aria-current="page"]');
    if (cur && stList.scrollWidth > stList.clientWidth) {
      const r = cur.getBoundingClientRect(), box = stList.getBoundingClientRect();
      stList.scrollLeft += r.left - box.left - (box.width - r.width) / 2;
    }
    const atEnd = () => {
      stList.classList.toggle("at-end", stList.scrollLeft + stList.clientWidth >= stList.scrollWidth - 4);
      stList.classList.toggle("not-start", stList.scrollLeft > 4);
    };
    stList.addEventListener("scroll", atEnd, { passive: true });
    addEventListener("resize", atEnd);
    atEnd();
  }

  // ---------------- devlog viewer: a card opens its video here instead of on Loom. The player comes from Loom (USA), so it
  // loads only after the visitor has said yes; the yes is kept until the browser tab is closed.
  // Each part has its own address (#v-<id>), so a link can open a video directly. Prev / Next step through the series.
  const dlv = document.querySelector(".dl-viewer");
  if (dlv && typeof dlv.showModal === "function") {
    const frame = dlv.querySelector(".dl-v-frame");
    let list = [], at = 0, opener = null, loomOk = false;
    try { loomOk = sessionStorage.getItem("loom-ok") === "1"; } catch (e) { /* asked again on the next page */ }
    const fill = i => {
      at = i;
      const a = list[i], d = a.dataset;
      frame.innerHTML = "";
      if (loomOk) play(d); else {
        frame.appendChild(dlv.querySelector(".dl-v-ask-text").content.cloneNode(true));
        frame.querySelector("button").addEventListener("click", () => {
          loomOk = true;
          try { sessionStorage.setItem("loom-ok", "1"); } catch (e) { /* asked again on the next page */ }
          frame.innerHTML = "";
          play(d);
        });
      }
      dlv.querySelector(".dl-v-label").textContent = d.label;
      dlv.querySelector("h2").textContent = d.title;
      dlv.querySelector(".dl-v-meta").textContent = d.meta;
      dlv.querySelector(".dl-v-body").textContent = d.text;
      dlv.querySelector(".dl-v-loom").href = a.href;
      dlv.querySelector(".dl-v-prev").disabled = i === 0;
      dlv.querySelector(".dl-v-next").disabled = i === list.length - 1;
      history.replaceState(null, "", "#" + a.closest(".dl-card").id);
    };
    const play = d => {
      const f = document.createElement("iframe");
      f.src = "https://www.loom.com/embed/" + d.loom + "?autoplay=1";
      f.title = d.title;
      f.allow = "fullscreen; picture-in-picture; autoplay";
      f.allowFullscreen = true;
      f.referrerPolicy = "strict-origin-when-cross-origin";
      f.style.aspectRatio = d.ratio;
      frame.appendChild(f);
      document.dispatchEvent(new CustomEvent("devlog-video", { detail: true }));
    };
    const openCard = a => {
      list = [...a.closest(".dl-grid").querySelectorAll(".dl-open")];
      opener = a;
      fill(list.indexOf(a));
      if (!dlv.open) dlv.showModal();
    };
    document.addEventListener("click", e => {
      const big = e.target.closest(".dl-latest-open");      // the newest video, shown large: the same viewer
      const a = big ? document.querySelector("#v-" + big.dataset.v + " .dl-open") : e.target.closest(".dl-open");
      if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      openCard(a);
      if (big) opener = big;
    });
    dlv.querySelector(".dl-v-prev").addEventListener("click", () => fill(at - 1));
    dlv.querySelector(".dl-v-next").addEventListener("click", () => fill(at + 1));
    dlv.querySelector(".dl-v-close").addEventListener("click", () => dlv.close());
    dlv.addEventListener("click", e => { if (e.target === dlv) dlv.close(); });
    dlv.addEventListener("close", () => {
      frame.innerHTML = "";   // stops the video
      document.dispatchEvent(new CustomEvent("devlog-video", { detail: false }));
      history.replaceState(null, "", location.pathname + location.search);
      if (opener) opener.focus();
    });
    const fromHash = document.querySelector(location.hash && location.hash.startsWith("#v-") ? location.hash + " .dl-open" : null);
    if (fromHash) openCard(fromHash);
  }

  // ---------------- two pictures on top of each other: the slider moves the seam
  document.querySelectorAll(".compare input").forEach(r => {
    const set = () => r.closest(".compare").style.setProperty("--at", r.value + "%");
    r.addEventListener("input", set); set();
  });
  // ---------------- one place at four times of day
  document.querySelectorAll(".daytime").forEach(d => {
    const pics = d.querySelectorAll(".daytime-frame img"), tabs = d.querySelectorAll("button");
    tabs.forEach((b, i) => b.addEventListener("click", () => {
      pics.forEach((p, k) => p.classList.toggle("on", k === i));
      tabs.forEach((x, k) => x.setAttribute("aria-pressed", k === i ? "true" : "false"));
    }));
  });

  // ---------------- lightbox
  const lb = document.querySelector(".lightbox");
  if (!lb) return;
  const lbImg = lb.querySelector("img");
  const lbCap = lb.querySelector("figcaption");
  let links = [], idx = 0, lastFocus = null;

  function show(i) {
    idx = (i + links.length) % links.length;
    const a = links[idx];
    lbImg.src = a.href;
    lbImg.alt = (a.querySelector("img") || {}).alt || "";
    lbCap.textContent = a.dataset.caption || "";
    const multi = links.length > 1;
    if (multi) {                                         // where you are in this gallery, e.g. "3 / 47"
      const n = document.createElement("span");
      n.className = "lb-count";
      n.textContent = `${idx + 1} / ${links.length}`;
      lbCap.appendChild(n);
    }
    lb.querySelector(".lb-prev").hidden = !multi;
    lb.querySelector(".lb-next").hidden = !multi;
  }
  function open(a) {
    const scope = a.closest(".gallery, section, main") || document;
    links = [...scope.querySelectorAll("a.lb")];
    lastFocus = a;
    show(links.indexOf(a));
    lb.hidden = false;
    document.body.style.overflow = "hidden";
    lb.querySelector(".lb-close").focus();
  }
  function close() {
    lb.hidden = true;
    lbImg.src = "";
    document.body.style.overflow = "";
    if (lastFocus) lastFocus.focus();
  }
  document.addEventListener("click", e => {
    const a = e.target.closest("a.lb");
    if (a) { e.preventDefault(); open(a); }
  });
  lb.querySelector(".lb-close").addEventListener("click", close);
  lb.querySelector(".lb-prev").addEventListener("click", () => show(idx - 1));
  lb.querySelector(".lb-next").addEventListener("click", () => show(idx + 1));
  lb.addEventListener("click", e => { if (e.target === lb) close(); });
  let downX = null;                                      // swipe left and right on a touch screen
  lb.addEventListener("touchstart", e => { downX = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  lb.addEventListener("touchend", e => {
    if (downX === null || links.length < 2) return;
    const dx = e.changedTouches[0].clientX - downX;
    if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1));
    downX = null;
  });
  document.addEventListener("keydown", e => {
    if (lb.hidden) return;
    if (e.key === "Escape") close();
    if (e.key === "ArrowLeft") show(idx - 1);
    if (e.key === "ArrowRight") show(idx + 1);
  });
})();

/* Images: no context menu ("Save image as") and no dragging out of the page (user, 2026-11-11). A deterrent only. */
(function () {
  const onImage = el => el && (el.tagName === "IMG" || (el.closest && el.closest("picture, figure, .lightbox")));
  document.addEventListener("contextmenu", e => { if (onImage(e.target)) e.preventDefault(); });
  document.addEventListener("dragstart", e => { if (e.target && e.target.tagName === "IMG") e.preventDefault(); });
})();

/* The children's game "Dragon" (journey/the-dragon.html): stand in a lamp at nine. Each round the lamp you stand in goes out while the count is running,
   a little later every time, until only one is left. */
(function () {
  const box = document.querySelector(".nine");
  if (!box) return;
  const lamps = [...box.querySelectorAll(".nine-lamp")], you = box.querySelector(".nine-you"), count = box.querySelector(".nine-count");
  const say = box.querySelector(".nine-say"), go = box.querySelector(".nine-go"), text = box.dataset;
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches ? 1.5 : 1;
  const ROUNDS = [{ step: 720, out: 4 }, { step: 640, out: 5 }, { step: 560, out: 6 }];
  let at = -1, running = false;
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const lit = k => k >= 0 && !lamps[k].classList.contains("is-out");
  function stand(k) { at = k; if (k < 0) delete you.dataset.at; else you.dataset.at = k; }
  function putOut(k) { lamps[k].classList.add("is-out"); lamps[k].setAttribute("aria-disabled", "true"); }
  lamps.forEach((l, k) => l.addEventListener("click", () => { if (lit(k)) stand(k); }));
  async function play() {
    if (running) return;
    running = true; go.disabled = true;
    lamps.forEach(l => { l.classList.remove("is-out"); l.removeAttribute("aria-disabled"); });
    say.textContent = text.ready;
    let won = true;
    for (const round of ROUNDS) {
      for (let n = 1; n <= 9; n++) {
        count.textContent = n;
        if (n === round.out) {
          const left = lamps.map((_, k) => k).filter(lit);
          putOut(lit(at) ? at : left[Math.floor(Math.random() * left.length)]);
          say.textContent = lit(at) || at < 0 ? text.ready : text.out;
        }
        await wait(round.step * calm);
      }
      won = lit(at);
      box.classList.add("is-fire");
      await wait(420);
      box.classList.remove("is-fire");
      if (!won) break;
      if (round !== ROUNDS[ROUNDS.length - 1]) { say.textContent = text.safe; count.textContent = ""; await wait(1100 * calm); }
    }
    say.textContent = won ? text.won : text.lost;
    count.textContent = "";
    go.textContent = text.again; go.disabled = false; running = false;
    stand(won ? at : -1);
  }
  go.addEventListener("click", play);
  box.hidden = false;
})();
