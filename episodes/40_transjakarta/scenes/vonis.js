// Vonis: folder summary, KASUS DITUTUP on "ditutup", comment ask on "Tulis", then the title cover with the bus icon.
scene((f, { S, D, w }) => {
  const K = F1.casefile;
  const T = K.T;
  const mono = "'JetBrains Mono',monospace";
  const sans = "'Nunito Sans',sans-serif";
  const folder = K.folder(f, {
    at: -12, y: 270, h: 600,
    html: `<div style="font:700 26px ${mono};color:${T.ink2}">BERKAS · ${F1.esc(F1.CONFIG.case.id)}</div><div style="font:700 66px/1.02 Oswald;text-transform:uppercase;margin-top:12px">TARIF TRANSJAKARTA<br><span style="${K.hl(f, w("Januari") + 2)}">naik 1 Januari 2027</span></div><div style="font:700 30px/1.4 ${sans};margin-top:22px"><span style="color:${T.red}">!</span> NOMINAL BELUM DITETAPKAN</div><div style="font:700 30px/1.4 ${sans}"><span style="color:${T.teal}">✓</span> GRATIS: 15 → 21 GOLONGAN</div><div style="font:700 30px/1.4 ${sans}"><span style="color:${T.teal}">✓</span> Rp1: 24, 25, 31 DES & 1 JAN</div>`,
  });
  const art = F1.join(
    folder,
    K.stamp(f, { at: w("ditutup"), x: 300, y: 870, rot: -7, text: "KASUS DITUTUP", size: 76 }),
    K.card(f, { at: w("Tulis") - 6, x: 72, y: 1030, w: 888, bg: T.ink, pad: "22px 32px", html: `<div style="font:700 24px ${mono};color:${T.paper}">● TULIS DI KOMENTAR</div><div style="font:700 50px/1.1 Oswald;color:${T.paper};margin-top:6px">KALAU Rp5.000, <span style="color:${T.onInkA}">TETAP NAIK?</span></div>` }),
    K.box(f, { at: -10, x: 72, y: 1208, w: 888, html: `<div style="font:600 20px ${mono};color:${T.ink2}">Ringkasan berita 2–8 Des 2026. Cek pengumuman resmi Pemprov DKI.</div>` }),
  );
  return F1.join(
    K.page(f, D, art),
    K.head(f, D, { step: 4, label: "VONIS" }),
    K.cast(S, f, [{ src: K.CAST.nisa, x: 200, y: 1200, w: 320 }]),
    K.cover(f, S, { lines: [{ t: "TARIF TRANSJAKARTA" }, { t: "NAIK 1 JANUARI", accent: true }, { t: "KAMU KENA?", accent: true }], tag: "NOMINAL BELUM DITETAPKAN · 21 GOLONGAN GRATIS", icon: "bus", size: 100 }),
  );
});
