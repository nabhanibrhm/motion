// Hook: schematic overtake at Turn 9 on lap 57 of 58 (VER passes PIA on the inside under braking, completes the pass at the apex on "menang"). Frame 0 shows the claim.
scene((f, { S, D, w, n, FONT }) => {const NO_WHIP = true;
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

  const T = [[60.0, 640.0, 0.0], [71.5, 632.2, 13.9], [83.0, 624.5, 27.7], [94.5, 616.8, 41.6], [106.0, 609.0, 55.5], [117.5, 601.2, 69.3], [129.0, 593.5, 83.2], [140.5, 585.8, 97.1], [152.0, 578.0, 110.9], [163.5, 570.2, 124.8], [175.0, 562.5, 138.7], [186.5, 554.8, 152.5], [198.0, 547.0, 166.4], [209.5, 539.2, 180.3], [221.0, 531.5, 194.1], [232.5, 523.8, 208.0], [244.0, 516.0, 221.9], [255.5, 508.2, 235.8], [267.0, 500.5, 249.6], [278.5, 492.8, 263.5], [290.0, 485.0, 277.4], [301.5, 477.2, 291.2], [313.0, 469.5, 305.1], [324.5, 461.8, 319.0], [336.0, 454.0, 332.8], [347.5, 446.2, 346.7], [359.0, 438.5, 360.6], [370.5, 430.8, 374.4], [382.0, 423.0, 388.3], [393.5, 415.2, 402.2], [405.0, 407.5, 416.0], [416.5, 399.8, 429.9], [428.0, 392.0, 443.8], [439.5, 384.2, 457.6], [451.0, 376.5, 471.5], [462.5, 368.8, 485.4], [474.0, 361.0, 499.2], [485.5, 353.2, 513.1], [497.0, 345.5, 527.0], [508.5, 337.8, 540.8], [520.0, 330.0, 554.7], [525.3, 326.2, 561.3], [530.5, 322.2, 567.8], [535.5, 318.0, 574.3], [540.3, 313.6, 580.9], [544.9, 308.9, 587.4], [549.3, 304.1, 594.0], [553.5, 299.0, 600.5], [557.5, 293.8, 607.1], [561.2, 288.5, 613.6], [564.7, 282.9, 620.2], [568.0, 277.2, 626.7], [571.0, 271.4, 633.2], [573.7, 265.5, 639.8], [576.2, 259.4, 646.3], [578.4, 253.3, 652.9], [580.3, 247.0, 659.4], [582.0, 240.7, 666.0], [583.4, 234.3, 672.5], [584.5, 227.8, 679.1], [585.3, 221.4, 685.6], [585.9, 214.8, 692.1], [586.1, 208.3, 698.7], [586.1, 201.7, 705.2], [585.8, 195.2, 711.8], [585.2, 188.7, 718.3], [584.3, 182.2, 724.9], [583.2, 175.8, 731.4], [581.7, 169.4, 738.0], [580.0, 163.1, 744.5], [578.0, 156.8, 751.0], [575.8, 150.7, 757.6], [573.2, 144.7, 764.1], [570.4, 138.7, 770.7], [567.4, 132.9, 777.2], [564.1, 127.3, 783.8], [560.6, 121.8, 790.3], [556.8, 116.4, 796.9], [552.8, 111.3, 803.4], [548.6, 106.3, 809.9], [544.1, 101.5, 816.5], [539.5, 96.8, 823.0], [534.6, 92.4, 829.6], [529.6, 88.3, 836.1], [524.4, 84.3, 842.7], [519.0, 80.6, 849.2], [513.5, 77.1, 855.8], [507.8, 73.8, 862.3], [502.0, 70.8, 868.8], [496.0, 68.1, 875.4], [490.0, 65.6, 881.9], [477.8, 60.9, 894.9], [465.7, 56.3, 907.9], [453.6, 51.6, 920.9], [441.4, 46.9, 933.9], [429.3, 42.3, 946.9], [417.2, 37.6, 959.9], [405.0, 32.9, 972.9], [392.9, 28.3, 985.9], [380.8, 23.6, 998.9], [368.6, 19.0, 1011.9], [356.5, 14.3, 1024.9], [344.4, 9.6, 1037.9], [332.2, 5.0, 1050.9], [320.1, 0.3, 1063.9], [308.0, -4.4, 1076.9], [295.8, -9.0, 1089.9], [283.7, -13.7, 1102.9], [271.6, -18.4, 1115.9], [259.4, -23.0, 1128.9], [247.3, -27.7, 1141.9], [235.2, -32.3, 1154.9], [223.0, -37.0, 1167.9], [210.9, -41.7, 1180.9], [198.8, -46.3, 1193.9], [186.6, -51.0, 1206.9], [174.5, -55.7, 1219.9], [162.3, -60.3, 1232.9], [150.2, -65.0, 1245.9], [138.1, -69.7, 1258.9], [125.9, -74.3, 1271.9], [113.8, -79.0, 1284.9], [101.7, -83.6, 1297.9], [89.5, -88.3, 1310.9], [77.4, -93.0, 1323.9], [65.3, -97.6, 1336.9], [53.1, -102.3, 1349.9], [41.0, -107.0, 1362.9], [28.9, -111.6, 1375.9], [16.7, -116.3, 1388.9], [4.6, -121.0, 1401.9]], L = T[T.length - 1][2], APEX = 718.3;
  const at = (s) => { s = Math.max(0, Math.min(L - 0.01, s)); let i = 1; while (i < T.length - 1 && T[i][2] < s) i++;
    const a = T[i - 1], b = T[i], k = (s - a[2]) / Math.max(0.001, b[2] - a[2]);
    return { x: a[0] + (b[0] - a[0]) * k, y: a[1] + (b[1] - a[1]) * k, h: Math.atan2(b[1] - a[1], b[0] - a[0]) }; };
  const sm = (x) => { x = cl(x); return x * x * (3 - 2 * x); };
  const Am = Math.max(40, w("menang")), PX = X0, PY = 250;
  const sP = (t) => t < Am ? 150 + (APEX - 150) * (t / Am) : APEX + (L + 60 - APEX) * Math.pow((t - Am) / Math.max(1, D - Am), 1.15);
  const gap = (t) => 62 - 132 * sm((t - Am * 0.15) / (Am * 0.85));
  const lat = (t) => 24 * Math.sin(Math.PI * cl((t - Am * 0.1) / (Am * 1.3)));
  const car = (s, off, col, txt, txtCol, big, lo) => {
    const p = at(s), nx = Math.sin(p.h), ny = -Math.cos(p.h), x = p.x + nx * off, y = p.y + ny * off;
    return `<div style="position:absolute;left:${n(x - 30)}px;top:${n(y - 12)}px;width:60px;height:24px;border-radius:12px 8px 8px 12px;background:${col};transform:rotate(${n(p.h * 180 / Math.PI, 2)}deg);box-shadow:0 0 ${big ? 26 : 0}px rgba(230,252,41,0.55)"><div style="position:absolute;right:-6px;top:3px;width:8px;height:18px;border-radius:3px;background:${col}"></div></div>` +
      `<div style="position:absolute;left:${n(x + nx * lo - 34)}px;top:${n(y + ny * lo - 14)}px;width:68px;text-align:center;padding:3px 0 1px;border-radius:6px;background:${txtCol};font-family:${mono};font-weight:700;font-size:20px;letter-spacing:2px;color:${BG}">${txt}</div>`;
  };
  const trail = (t) => { let h = ""; for (let k = 1; k <= 7; k++) { const tt = t - k * 2; if (tt < 0) break; const p = at(sP(tt) - gap(tt)), o = lat(tt), x = p.x + Math.sin(p.h) * o, y = p.y - Math.cos(p.h) * o;
    h += `<div style="position:absolute;left:${n(x - 7)}px;top:${n(y - 7)}px;width:14px;height:14px;border-radius:50%;background:${VO};opacity:${n(0.42 - k * 0.055, 3)}"></div>`; } return h; };
  const d = "M" + T.map(p => `${p[0]},${p[1]}`).join(" L");
  const vAhead = gap(f) < 0;
  const track = `<svg style="position:absolute;left:0;top:0" width="${WIDE}" height="660"><path d="${d}" fill="none" stroke="#3A3D46" stroke-width="96" stroke-linecap="butt" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${GR}" stroke-width="84" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${LN}" stroke-width="3" stroke-dasharray="18 22" stroke-linejoin="round"/></svg>`;
  const lbl = `<div style="position:absolute;right:24px;bottom:20px;font-family:${mono};font-weight:600;font-size:21px;letter-spacing:3px;color:${MU}">TIKUNGAN 9 · <span style="color:${TX}">LAP 57/58</span> · SKEMA</div>`;
  const p1 = pop(Am, 10);
  const pchip = p1 > 0 ? `<div style="position:absolute;right:24px;top:16px;opacity:${n(p1, 3)};transform:scale(${n(1.4 - 0.4 * p1, 3)});padding:6px 16px 3px;border-radius:8px;background:${VO};font-family:${osw};font-weight:700;font-size:40px;color:${BG}">VER P1</div>` : "";
  const panel = `<div style="position:absolute;left:${PX}px;top:${PY}px;width:${WIDE}px;height:660px;border-radius:22px;overflow:hidden;background:#15171B">` +
    track + trail(f) + car(sP(f), -12, TX, "PIA", TX, false, -50) + car(sP(f) - gap(f), lat(f), VO, "VER", VO, vAhead, 50) + lbl + pchip + `</div>`;
  return done(
    panel,
    head(960, "MENYALIP & MENANG,\n*TAPI BUKAN JUARA*", 96, -12),
    row(1205, w("juara"), "JUARA DUNIA 2026", "Kimi Antonelli, *20 tahun*", "F1.com, ESPN"),
    strip(1, "F1 ABU DHABI 2026 · FINAL MUSIM"));
});
