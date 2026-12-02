// Vonis: folder summary, KASUS DITUTUP on "ditutup", comment ask on "Tulis", then the title cover with a large platform departure board (next train 17 MNT).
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
  const sans = "'Nunito Sans',sans-serif";
  const folder = K.folder(f, {
    at: -12, y: 270, h: 600,
    html: `<div style="font:700 26px ${mono};color:${T.ink2}">BERKAS · ${F1.esc(F1.CONFIG.case.id)}</div><div style="font:700 66px/1.02 Oswald;text-transform:uppercase;margin-top:12px">JADWAL BARU KRL<br><span style="${K.hl(f, w("padat") + 2)}">stasiun padat</span></div><div style="font:700 30px/1.4 ${sans};margin-top:22px"><span style="color:${T.red}">!</span> JAM SIBUK BEKASI: TIAP 17 MENIT</div><div style="font:700 30px/1.4 ${sans}"><span style="color:${T.red}">!</span> PENUMPUKAN DI SUDIRMAN, TN. ABANG, DURI</div><div style="font:700 30px/1.4 ${sans}"><span style="color:${T.teal}">✓</span> KAI MINTA MAAF, JANJI EVALUASI</div><div style="font:700 30px/1.4 ${sans};color:${T.ink2}"><span style="color:${T.teal}">✓</span> TOTAL PERJALANAN: 1.079 / HARI</div>`,
  });
  const art = F1.join(
    folder,
    K.stamp(f, { at: w("ditutup"), x: 300, y: 870, rot: -7, text: "KASUS DITUTUP", size: 76 }),
    K.card(f, { at: w("Tulis") - 6, x: 72, y: 1030, w: 888, bg: T.ink, pad: "22px 32px", html: `<div style="font:700 24px ${mono};color:${T.paper}">● TULIS DI KOMENTAR</div><div style="font:700 50px/1.1 Oswald;color:${T.paper};margin-top:6px">LINTAS KAMU <span style="color:${T.onInkA}">MAKIN PARAH?</span></div>` }),
    K.box(f, { at: -10, x: 72, y: 1208, w: 888, html: `<div style="font:600 20px ${mono};color:${T.ink2}">Ringkasan berita 1–2 Des 2026. Cek jadwal di kanal resmi KAI Commuter.</div>` }),
  );
  const row = (dest, min, red) => `<div style="display:flex;justify-content:space-between;align-items:baseline;padding:18px 34px;border-top:3px solid #2c3a3a"><div style="font:700 50px/1 ${mono};color:#e8e2d0">${dest}</div><div style="font:700 64px/1 ${mono};color:${red ? "#ff4d4d" : "#f2c14e"}">${min}</div></div>`;
  const board = `<div style="margin:30px 20px 0">${train(6, 136, 70)}</div><div style="margin:18px 20px 0;background:#111a1a;border:8px solid ${T.ink};border-radius:20px;overflow:hidden;box-shadow:0 14px 0 rgba(0,0,0,.25)"><div style="padding:18px 34px;font:700 30px ${mono};color:#8fb3b0;letter-spacing:3px">KEDATANGAN BERIKUTNYA</div>${row("BEKASI", "17 MNT", true)}${row("CIKARANG", "17 MNT", true)}${row("JAKARTA KOTA", "PENUH", false)}</div>`;
  return F1.join(
    K.page(f, D, art),
    K.head(f, D, { step: 5, label: "VONIS" }),
    K.cast(S, f, [{ src: K.CAST.nisa, x: 200, y: 1200, w: 320 }]),
    K.cover(f, S, { lines: [{ t: "JADWAL BARU KRL" }, { t: "KERETAMU", accent: true }, { t: "MAKIN LAMA?", accent: true }], tag: "GAPEKA 2026 · JAM SIBUK TIAP 17 MENIT", size: 110, art: board }),
  );
});
