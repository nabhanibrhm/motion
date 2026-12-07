// Comeback: Márquez on track (Lukas Raich, CC BY-SA 4.0); rows for the broken foot and the missed race; the comment-question chip on "comeback".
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

  // schematic gap chart: 0 -> -102 (June) -> +40 (end), drawn over the scene
  const pts = [[0, 0], [0.12, -30], [0.22, -70], [0.3, -102], [0.45, -62], [0.6, -22], [0.75, 8], [0.88, 26], [1, 40]];
  const CX = X0 + 10, CWD = WIDE - 150, Y0 = 740, SC = 1.55;
  const P = pts.map(([a, b]) => [CX + a * CWD, Y0 - b * SC]);
  const path = "M" + P.map(([a, b]) => `${n(a)},${n(b)}`).join(" L");
  const draw = cl((f - 6) / Math.max(1, D * 0.7));
  const L = 1400;
  const lab = (i, t, c, at) => { const p2 = cl((draw - at) * 8); return p2 > 0 ? `<div style="position:absolute;left:${n(P[i][0] - 10)}px;top:${n(P[i][1] + (i === 3 ? 18 : -62))}px;opacity:${n(p2, 3)};font-family:${osw};font-weight:700;font-size:40px;color:${c};white-space:nowrap">${t}</div>` : ""; };
  const CHART = `<div style="position:absolute;left:${X0}px;top:665px;font-family:${mono};font-weight:600;font-size:19px;letter-spacing:3px;color:${MU}">SELISIH POIN DGN PEMUNCAK · SKEMA</div>` +
    `<div style="position:absolute;left:${X0}px;top:${Y0}px;width:${WIDE}px;height:2px;background:${LN}"></div>` +
    `<svg style="position:absolute;left:0;top:0" width="1080" height="1100"><path d="${path}" fill="none" stroke="${VO}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="${L}" stroke-dashoffset="${n(L * (1 - draw))}"/></svg>` +
    lab(3, "−102 · JUNI", TX, 0.3) + lab(8, "+40 · AKHIR", VO, 0.98);
  const q = pop(w("comeback"), 10);
  const chip = q > 0 ? `<div style="position:absolute;left:${X0}px;top:1230px;width:${WIDE}px;opacity:${n(q, 3)};transform:scale(${n(1.15 - 0.15 * q, 3)});transform-origin:0 50%;padding:22px 28px 16px;border-radius:16px;background:${VO};font-family:${osw};font-weight:700;font-size:62px;line-height:1.05;color:${BG}">COMEBACK TERBESAR?<div style="font-family:${mono};font-weight:600;font-size:22px;letter-spacing:3px;margin-top:6px">TULIS DI KOMENTAR</div></div>` : "";
  return done(
    photo("public/photos/marquez-race.jpg", X0, 220, WIDE, 420, "Lukas Raich / Wikimedia Commons (CC BY-SA 4.0)", { pos: "55% 50%", pan: [-120, 0], streak: true }),
    CHART,
    row(1000, w("patah"), "LE MANS", "Kaki *patah*", "motogp.com, Al Jazeera"),
    row(1105, w("absen"), "BARCELONA", "*Absen* satu seri", "motogp.com, Al Jazeera"),
    chip, strip(3, "COMEBACK"));
});
