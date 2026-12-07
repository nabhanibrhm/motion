// Penutup: Antonelli vs Verstappen split, question on "Jadi", then the cover card (last ~1.2 s).
scene((f, { S, D, w, n, FONT }) => {const NO_WHIP = false;
  const BG = "#0E0F12", GR = "#1A1C21", TX = "#F4F3EF", MU = "#8C9099", LN = "#2A2C33", VO = "#E6FC29";
  const { mono, osw } = FONT;
  const X0 = 72, WIDE = 888;
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const pop = (at, len = 10) => F1.ramp(f, at, len, F1.expoOut);
  const esc = F1.esc;
  const mark = (t) => esc(t).replace(/\*([^*]+)\*/g, `<span style="color:${VO}">$1</span>`);
  const bg = `<div style="position:absolute;inset:0;background:${BG}"></div>` +
    `<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,0.015) 0 2px,transparent 2px 5px)"></div>`;
  const CASE = F1.cine.CASE;
  const fill = cl(f / Math.max(1, D - 1));
  const strip = (STEP, label) => {
    const segs = Array.from({ length: CASE.steps }, (_, i) => {
      const k = i + 1 < STEP ? 1 : i + 1 === STEP ? fill : 0;
      return `<div style="flex:1;height:5px;border-radius:3px;background:${LN};overflow:hidden"><div style="width:${n(100 * k, 2)}%;height:100%;background:${i + 1 === STEP ? VO : TX}"></div></div>`;
    }).join("");
    return `<div style="position:absolute;left:${X0}px;top:140px;width:${WIDE}px">
<div style="font-family:${mono};font-weight:600;font-size:22px;letter-spacing:3px;color:${MU};white-space:nowrap"><span style="color:${VO}">//</span> ${esc(CASE.id)} <span style="color:${TX}">· ${esc(label)}</span></div>
<div style="display:flex;gap:8px;margin-top:14px">${segs}</div></div>`;
  };
  // photo card: push-in + camera pan (opt.pan [dx,dy] px over the scene), optional speed streaks (opt.streak), credit chip on the photo
  const photo = (src, x, y, pw, ph, cred, opt = {}) => {
    const p = pop(opt.at ?? 0, 12), e = F1.expoOut(fill) * 0.35 + fill * 0.65, zoom = 1.08 + (opt.zoom ?? 0.10) * e;
    const [dx, dy] = opt.pan ?? [0, 0];
    let streaks = "";
    if (opt.streak) {
      for (let i = 0; i < 9; i++) {
        const sy = ((i * 97) % 100) / 100 * ph, len = 160 + ((i * 53) % 5) * 70, sp = 38 + (i % 3) * 14;
        const sx = pw + 200 - ((f * sp + i * 311) % (pw + 600));
        streaks += `<div style="position:absolute;left:${n(sx)}px;top:${n(sy)}px;width:${len}px;height:${2 + (i % 2) * 2}px;background:linear-gradient(90deg,rgba(244,243,239,0),rgba(244,243,239,${0.35 + (i % 3) * 0.12}));border-radius:2px"></div>`;
      }
    }
    return `<div style="position:absolute;left:${x}px;top:${y}px;width:${pw}px;height:${ph}px;border-radius:${opt.r ?? 22}px;overflow:hidden;background:${GR};opacity:${n(p, 3)};transform:translateY(${n((1 - p) * 24)}px)">` +
      `<div style="position:absolute;inset:0;transform-origin:${opt.origin ?? "50% 40%"};transform:translate(${n(dx * (e - 0.5))}px,${n(dy * (e - 0.5))}px) scale(${n(zoom, 4)})">` +
      `<img src="${src}" style="position:absolute;left:0;top:0;width:${pw}px;height:${ph}px;object-fit:cover;object-position:${opt.pos ?? "50% 30%"};filter:saturate(${opt.sat ?? 0.85}) contrast(1.06)"></div>` +
      streaks +
      `<div style="position:absolute;inset:0;box-shadow:inset 0 0 0 2px rgba(230,252,41,${n(0.5 * (1 - cl((f - (opt.at ?? 0)) / 14)), 3)})"></div>` +
      `<div style="position:absolute;left:0;right:0;bottom:0;height:${Math.round(ph * 0.35)}px;background:linear-gradient(transparent,rgba(14,15,18,0.85))"></div>` +
      (cred ? `<div style="position:absolute;left:12px;bottom:12px;max-width:${pw - 24}px;padding:5px 10px 3px;border-radius:6px;background:rgba(14,15,18,0.78);font-family:${mono};font-weight:500;font-size:${opt.cs ?? 17}px;color:${TX};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">Foto: ${esc(cred)}</div>` : "") +
      `</div>`;
  };
  const kicker = (y, t, at = 0) => { const p = pop(at, 10); return `<div style="position:absolute;left:${X0}px;top:${y}px;opacity:${n(p, 3)};font-family:${mono};font-weight:600;font-size:24px;letter-spacing:4px;color:${MU};white-space:nowrap"><span style="display:inline-block;width:12px;height:12px;border-radius:50%;background:${VO};margin-right:12px;vertical-align:2px"></span>${mark(t)}</div>`; };
  const head = (y, t, size = 88, at = 0) => { const p = pop(at, 12); return `<div style="position:absolute;left:${X0}px;top:${y}px;width:${WIDE}px;opacity:${n(p, 3)};transform:translateY(${n((1 - p) * 20)}px);font-family:${osw};font-weight:700;font-size:${size}px;line-height:1.02;letter-spacing:0.5px;color:${TX};white-space:pre-line">${mark(t)}</div>`; };
  const row = (y, at, label, text, src) => {
    const p = pop(at, 10); if (p <= 0) return "";
    return `<div style="position:absolute;left:${X0}px;top:${y}px;width:${WIDE}px;opacity:${n(cl(p * 1.6), 3)};transform:translateX(${n((1 - p) * 28)}px)">` +
      `<div style="position:absolute;left:0;top:10px;width:14px;height:14px;background:${VO};transform:skewX(-18deg)"></div>` +
      `<div style="position:absolute;left:34px;top:0;font-family:${mono};font-weight:600;font-size:21px;letter-spacing:3px;color:${MU};white-space:nowrap">${esc(label)}${src ? ` · ${esc(src)}` : ""}</div>` +
      `<div style="position:absolute;left:34px;top:32px;font-family:${osw};font-weight:700;font-size:52px;line-height:1.05;color:${TX};white-space:nowrap">${mark(text)}</div></div>`;
  };
  const stamp = (x, y, t, at, rot = -8) => {
    const p = pop(at, 8); if (p <= 0) return "";
    const s = 1.6 - 0.6 * p;
    return `<div style="position:absolute;left:${x}px;top:${y}px;transform:rotate(${rot}deg) scale(${n(s, 3)});opacity:${n(cl(p * 1.4), 3)};padding:10px 22px 6px;border:6px solid ${VO};border-radius:10px;font-family:${osw};font-weight:700;font-size:64px;letter-spacing:2px;color:${VO};background:rgba(14,15,18,0.55);white-space:nowrap">${esc(t)}</div>`;
  };
  const WHIP = !NO_WHIP;
  const done = (...parts) => F1.join(F1.cine.stage(f, D, bg + parts.join(""), { zoom: 0.01, whip: WHIP }), F1.cine.vignette(0.18, "50% 50%", 55));

  const coverAt = D - 36;
  if (f >= coverAt) {
    const p = pop(coverAt, 8);
    return F1.join(bg,
      `<div style="position:absolute;inset:0;opacity:${n(p, 3)}"><img src="public/photos/verstappen.jpg" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;object-position:50% 15%;filter:saturate(0.8) contrast(1.05)"></div>` +
      `<div style="position:absolute;left:0;right:0;bottom:0;height:1100px;background:linear-gradient(transparent,${BG} 55%)"></div>` +
      `<div style="position:absolute;left:${X0}px;top:1075px;font-family:${mono};font-weight:600;font-size:26px;letter-spacing:4px;color:${MU}"><span style="color:${VO}">//</span> SPORTWIZZ · F1 ABU DHABI 2026</div>` +
      `<div style="position:absolute;left:${X0}px;top:1130px;width:${WIDE}px;font-family:${osw};font-weight:700;font-size:118px;line-height:1.0;color:${TX}">MENANG,<br>TAPI BUKAN<br><span style="color:${VO}">JUARA</span></div>` +
      `<div style="position:absolute;left:${X0}px;top:250px;padding:5px 10px 3px;border-radius:6px;background:rgba(14,15,18,0.78);font-family:${mono};font-size:17px;color:${TX}">Foto: ${esc("Yu Chu Chin / Wikimedia Commons (CC BY-SA 4.0)")}</div>`);
  }
  const q = pop(w("Jadi"), 10);
  const qcard = q > 0 ? `<div style="position:absolute;left:${X0}px;top:1010px;width:${WIDE}px;opacity:${n(q, 3)}"><div style="font-family:${mono};font-weight:600;font-size:24px;letter-spacing:4px;color:${MU}">JAWAB DI KOMENTAR</div><div style="font-family:${osw};font-weight:700;font-size:92px;line-height:1.02;color:${TX}">ANTONELLI ATAU<br><span style="color:${VO}">VERSTAPPEN?</span></div></div>` : "";
  const vs = pop(w("atau"), 8);
  return done(
    photo("public/photos/antonelli.jpg", X0, 220, 432, 700, null, { pos: "50% 25%", at: -10, r: 18 }),
    photo("public/photos/verstappen.jpg", X0 + 456, 220, 432, 700, null, { pos: "50% 22%", at: -4, r: 18 }),
    `<div style="position:absolute;left:${X0 + 384}px;top:520px;width:120px;height:120px;border-radius:50%;background:${VO};opacity:${n(0.3 + 0.7 * vs, 3)};transform:scale(${n(0.8 + 0.2 * vs, 3)});text-align:center;font-family:${osw};font-weight:700;font-size:56px;line-height:120px;color:${BG}">VS</div>`,
    `<div style="position:absolute;left:${X0}px;top:940px;width:${WIDE}px;font-family:${mono};font-size:15px;color:${MU}">Foto: ${esc("Yu Chu Chin / Wikimedia Commons (CC BY-SA 4.0) \u00b7 Yu Chu Chin / Wikimedia Commons (CC BY-SA 4.0)")}</div>`,
    qcard, strip(7, "MENURUT KAMU?"));
});
