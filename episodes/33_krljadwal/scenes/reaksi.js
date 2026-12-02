// Reaksi: three commuter quote cards (unnamed, by line) stacking on "delapan", "napas", "kesal".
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
  const quote = (at, y, who, q, red) => K.card(f, { at, x: 72, y, w: 888, pad: "22px 32px", html: `<div style="font:700 22px ${mono};color:${T.ink2};letter-spacing:2px">${who}</div><div style="font:700 54px/1.06 Oswald;margin-top:6px;color:${red ? T.red : T.ink}">“${q}”</div>` });
  const art = F1.join(
    K.kicker(f, { at: -10, text: "KATA PENUMPANG" }),
    quote(w("delapan") - 4, 290, "PENUMPANG LINTAS BOGOR", "DIKASIH 8 GERBONG ITU ANEH", false),
    quote(w("napas") - 6, 520, "PENUMPANG LINTAS BOGOR", "BARU SAMPAI BOJONGGEDE, NAPAS AJA SUSAH", true),
    quote(w("kesal") - 4, 790, "PENUMPANG LINTAS BEKASI", "JADWALNYA HARI INI, KELUARNYA JUGA BARU HARI INI", false),
    K.box(f, { at: w("delapan") + 4, x: 72, y: 1014, w: 888, html: `<div style="font:700 22px ${mono};color:${T.red};letter-spacing:2px;margin-bottom:8px">8 GERBONG · JAM SIBUK · PENUH</div><div style="transform:translateX(${(60 * (1 - F1.ramp(f, w("delapan") + 4, 30))).toFixed(1)}px)">${train(8, 104, 84, 5)}</div>` }),
    K.src(f, { at: -10, y: 1160, text: "Kompas · Liputan6 · 1–2 Des 2026" }),
  );
  return F1.join(K.page(f, D, art), K.head(f, D, { step: 3, label: "BUKTI 2 · REAKSI" }), K.cast(S, f, [{ src: K.CAST.muklis, x: 200, y: 1200, w: 320 }]));
});
