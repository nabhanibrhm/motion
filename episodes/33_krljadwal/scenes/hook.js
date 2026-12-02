// Hook: frame 0 already shows the claim (NAIK KRL TIAP HARI? STASIUN PENUH* + 15 -> 17 MENIT card), pen ring on "tiap hari", stamp MULAI 1 DES on "Selasa".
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
  const art = F1.join(
    K.chip(f, { at: -20, x: 72, y: 250, text: "JADWAL BARU KRL · GAPEKA 2026", teal: true }),
    K.title(f, { at: -20, y: 336, size: 124, lh: 0.98, html: `NAIK KRL<br><span style="position:relative;display:inline-block">TIAP HARI?${K.pen(f, { at: w("tiap") + 2, x: -40, y: -2, w: 700, h: 122 })}</span><br><span style="color:${T.teal}">STASIUN PENUH*</span>` }),
    K.box(f, { at: -20, x: 72, y: 722, html: `<div style="font:700 38px ${mono};color:${T.red};letter-spacing:2px">*KERETA BEKASI DATANG LEBIH LAMA</div>` }),
    K.stamp(f, { at: w("Selasa"), x: 150, y: 790, rot: -6, text: "MULAI 1 DES 2026", size: 68 }),
    K.card(f, { at: -20, x: 72, y: 900, w: 888, pad: "22px 34px", html: `<div style="font:700 24px ${mono};color:${T.ink2};letter-spacing:2px">JAM SIBUK · LINTAS BEKASI–CIKARANG</div><div style="font:700 60px/1.05 Oswald;margin-top:6px">TIAP <span style="color:${T.ink2}">15</span> → <span style="color:${T.red}">17 MENIT</span></div>` }),
    K.box(f, { at: -20, x: 72, y: 1064, w: 888, style: { overflow: "hidden" }, html: `<div style="transform:translateX(${(380 * (1 - F1.ramp(f, 0, 45))).toFixed(1)}px)">${train(5, 176, 88)}</div>` }),
    K.src(f, { at: -20, y: 1166, text: "Detik · Okezone · Kompas · 1–2 Des 2026" }),
  );
  return F1.join(K.page(f, D, art, { slide: false }), K.head(f, D, { step: 1, label: "KLAIM" }), K.cast(S, f, [{ src: K.CAST.nisa, x: 200, y: 1200, w: 320, at: -20 }]));
});
