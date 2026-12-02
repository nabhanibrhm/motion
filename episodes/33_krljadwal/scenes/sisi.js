// Sisi: three crowded stations, stamp KAI MINTA MAAF, promise card EVALUASI; then "Padahal": trips 1.065 -> 1.079 per hari.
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
  const b2 = w("Padahal") - 4;
  const stn = (at, y, name) => K.card(f, { at, out: b2, x: 72, y, w: 888, pad: "16px 30px", html: `<div style="display:flex;align-items:center;gap:24px"><div style="flex:none;width:26px;height:26px;border-radius:50%;background:${T.red}"></div><div style="font:700 54px/1.05 Oswald">ST. ${name}</div><div style="margin-left:auto;font:700 24px ${mono};color:${T.red}">PENUMPUKAN</div></div>` });
  const one = F1.join(
    K.kicker(f, { at: -10, out: b2, text: "TITIK PENUMPUKAN" }),
    stn(w("Sudirman") - 4, 290, "SUDIRMAN"),
    stn(w("Tanah") - 4, 420, "TANAH ABANG"),
    stn(w("Duri") - 4, 550, "DURI"),
    f < b2 ? K.stamp(f, { at: w("maaf"), x: 260, y: 700, rot: -7, text: "KAI MINTA MAAF", size: 70 }) : "",
    K.card(f, { at: w("mengevaluasi") - 4, out: b2, x: 72, y: 880, w: 888, bg: T.ink, pad: "22px 32px", html: `<div style="font:700 24px ${mono};color:${T.paper};letter-spacing:2px">JANJI KAI COMMUTER</div><div style="font:700 56px/1.05 Oswald;color:${T.paper};margin-top:6px">JADWAL AKAN <span style="color:${T.onInkA}">DIEVALUASI</span></div>` }),
  );
  // Looping streams of 2-car trains moving right; spacing shows frequency.
  const stream = (at, y, label, spacing, col) => {
    const L = 888 + 200, off = ((f - at) * 6) % spacing;
    let t = "";
    for (let x = -200 + off; x < L; x += spacing) t += `<div style="position:absolute;left:${x.toFixed(1)}px;top:40px">${train(2, 120, 72)}</div>`;
    return K.box(f, { at, x: 72, y, w: 888, h: 124, style: { overflow: "hidden" }, html: `<div style="font:700 24px ${mono};color:${col};letter-spacing:2px">${label}</div>${t}` });
  };
  const two = F1.join(
    K.kicker(f, { at: b2, text: "PADAHAL" }),
    K.card(f, { at: b2, x: 72, y: 300, w: 888, pad: "26px 32px", html: `<div style="font:700 24px ${mono};color:${T.ink2};letter-spacing:2px">TOTAL PERJALANAN KRL / HARI</div><div style="display:flex;align-items:baseline;gap:28px;margin-top:8px"><div style="font:700 84px/1 Oswald;color:${T.ink2}">1.065</div><div style="font:700 64px/1 Oswald">→</div><div style="font:700 96px/1 Oswald;color:${T.teal}">1.079</div></div>` }),
    K.box(f, { at: w("seribu") - 4, x: 72, y: 560, w: 888, html: `<div style="font:600 24px/1.45 ${mono};color:${T.ink2}">Total naik, tapi di jam sibuk lintas Bekasi keretanya lebih jarang: tiap 17 menit.</div>` }),
    stream(b2 + 6, 700, "TOTAL SEMUA LINTAS: NAIK", 300, T.teal),
    stream(w("seribu") + 6, 900, "JAM SIBUK LINTAS BEKASI: LEBIH JARANG", 640, T.red),
  );
  const at = { x: 200, y: 1200, w: 320 };
  const art = F1.join(one, two, f < b2 ? K.src(f, { at: -10, y: 1160, text: "Detik · Hasanah · Kumparan · 2 Des 2026" }) : K.src(f, { at: b2, y: 1160, text: "Liputan6 · Okezone · Metro TV" }));
  return F1.join(K.page(f, D, art), K.head(f, D, { step: 4, label: "BUKTI 3 · SISI KAI" }), K.cast(S, f, [{ src: K.CAST.nisa, ...at }, { src: K.CAST.muklis, ...at }]));
});
