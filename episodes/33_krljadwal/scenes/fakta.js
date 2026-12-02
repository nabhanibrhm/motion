// Fakta: BERANGKAT LEBIH AWAL -> headway 15 (struck) -> 17 MENIT -> all long-distance trains stop at Bekasi -> comment question (lintas kamu).
scene((f, { S, D, w }) => {
  const K = F1.casefile;
  const T = K.T;
  const mono = "'JetBrains Mono',monospace";
  // Side-view KRL train: n cars (front car on the right), cw px per car, h px tall; crowd = heads per car in the window band.
  const train = (n, cw, h, crowd = 0) => {
    const g = 6, W = n * (cw + g) - g, b = h - 12;
    let s = `<line x1="0" y1="${h - 2}" x2="${W}" y2="${h - 2}" stroke="${T.ink}" stroke-width="3"/>`;
    for (let i = 0; i < n; i++) {
      const x = i * (cw + g), nose = i === n - 1;
      s += `<rect x="${x + 2}" y="2" width="${cw - 4}" height="${b}" rx="${nose ? b * 0.32 : 7}" fill="${T.card}" stroke="${T.ink}" stroke-width="4"/>`;
      s += `<rect x="${x + 9}" y="${b * 0.18}" width="${cw - (nose ? 30 : 18)}" height="${b * 0.32}" rx="4" fill="#1d2b2b"/>`;
      for (let k = 0; k < crowd; k++) s += `<circle cx="${(x + 15 + k * ((cw - (nose ? 40 : 30)) / Math.max(1, crowd - 1))).toFixed(1)}" cy="${(b * 0.31 + (k % 2) * 4).toFixed(1)}" r="${(b * 0.075).toFixed(1)}" fill="#e8c9a0"/>`;
      s += `<rect x="${x + 4}" y="${b * 0.6}" width="${cw - 8}" height="${b * 0.1}" fill="${T.red}"/>`;
      for (const d of [0.3, 0.62]) s += `<rect x="${x + cw * d}" y="${b * 0.18}" width="${cw * 0.09}" height="${b * 0.76}" fill="none" stroke="${T.ink}" stroke-width="3"/>`;
      s += `<circle cx="${x + cw * 0.2}" cy="${h - 8}" r="6" fill="${T.ink}"/><circle cx="${x + cw * 0.8}" cy="${h - 8}" r="6" fill="${T.ink}"/>`;
    }
    return `<svg width="${W}" height="${h}" viewBox="0 0 ${W} ${h}" style="display:block;overflow:visible">${s}</svg>`;
  };
  const a2 = w("Kamu") - 6;
  // Two trains on one track; the gap between them is 15 -> 17 "minutes" (26 px per minute), stretching on "tujuh".
  const g17 = F1.ramp(f, w("tujuh"), 14);
  const gap = (15 + 2 * g17) * 22, frontX = 824 - 226, backX = frontX - 226 - gap;
  const gapDiagram = `<div style="position:relative;height:140px;margin-top:16px;overflow:hidden">
    <div style="position:absolute;left:${backX.toFixed(1)}px;top:44px">${train(2, 110, 70)}</div>
    <div style="position:absolute;left:${frontX}px;top:44px">${train(2, 110, 70)}</div>
    <div style="position:absolute;left:${(backX + 236).toFixed(1)}px;width:${(gap - 20).toFixed(1)}px;top:6px;text-align:center;font:700 30px/1 Oswald;color:${g17 > 0.5 ? T.red : T.ink2}">← ${g17 > 0.5 ? 17 : 15} MENIT →</div>
    <div style="position:absolute;left:0;right:0;top:112px;border-top:3px solid ${T.ink}"></div></div>`;
  const one = F1.join(
    K.kicker(f, { at: -10, out: a2, text: "ARTINYA BUAT KAMU" }),
    K.title(f, { at: -10, out: a2, y: 300, size: 100, html: `BERANGKAT<br><span style="color:${T.teal}">LEBIH AWAL</span>` }),
    K.card(f, { at: w("lima") - 4, out: a2, x: 72, y: 540, w: 888, pad: "24px 32px", html: `<div style="font:700 24px ${mono};color:${T.ink2};letter-spacing:2px">JARAK ANTARKERETA · JAM SIBUK</div><div style="display:flex;align-items:baseline;gap:30px;margin-top:8px"><div style="position:relative;font:700 96px/1 Oswald;color:${T.ink2}">15${K.strike(f, { at: w("tujuh") - 2, x: -8, y: 46, w: 110 })}</div><div style="font:700 70px/1 Oswald">→</div><div style="font:700 96px/1 Oswald;color:${T.red};opacity:${F1.ramp(f, w("tujuh"), 8).toFixed(2)}">17 MENIT</div></div><div style="font:600 22px/1.4 ${mono};color:${T.ink2};margin-top:10px">Lintas Bekasi–Cikarang (Blue Line), kata KAI Commuter.</div>${gapDiagram}` }),
    K.card(f, { at: w("wajib") - 4, out: a2, x: 72, y: 950, w: 888, bg: T.ink, pad: "22px 32px", html: `<div style="font:700 24px ${mono};color:${T.paper};letter-spacing:2px">ALASAN KAI: KESELAMATAN</div><div style="font:700 52px/1.08 Oswald;color:${T.paper};margin-top:6px">SEMUA KA JARAK JAUH<br><span style="color:${T.onInkA}">WAJIB BERHENTI DI BEKASI</span></div>` }),
  );
  const chip = (txt, on) => `<div style="flex:1;text-align:center;font:700 44px/1 Oswald;padding:22px 0;border:5px solid ${T.ink};border-radius:12px;background:${on ? T.teal : T.card};color:${on ? T.paper : T.ink}">${txt}</div>`;
  const ask = F1.join(
    K.card(f, { at: a2, x: 72, y: 340, w: 888, pad: "30px 34px", html: `<div style="font:700 24px ${mono};color:${T.teal};letter-spacing:2px">PERTANYAAN UNTUKMU</div><div style="font:700 74px/1 Oswald;margin-top:8px">KAMU NGALAMIN JUGA?</div><div style="display:flex;gap:20px;margin-top:26px">${chip("BEKASI", true)}${chip("BOGOR", false)}${chip("LAINNYA", false)}</div>` }),
    K.card(f, { at: w("komentar") - 6, x: 72, y: 800, w: 888, bg: T.ink, pad: "22px 32px", html: `<div style="font:700 56px/1.05 Oswald;color:${T.paper}">TULIS LINTASMU DI <span style="color:${T.onInkA}">KOMENTAR</span></div>` }),
  );
  const at = { x: 200, y: 1200, w: 320 };
  const art = F1.join(one, ask, f < a2 ? K.src(f, { at: -10, y: 1160, text: "Detik · Okezone · Hasanah · 2 Des 2026" }) : "");
  return F1.join(K.page(f, D, art), K.head(f, D, { step: 2, label: "BUKTI 1 · JARAK KERETA" }), K.cast(S, f, [{ src: K.CAST.muklis, ...at }, { src: K.CAST.nisa, ...at }]));
});
