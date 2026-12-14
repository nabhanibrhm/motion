// Hook: frame 0 shows the claim (TARIF TRANSJAKARTA NAIK 1 JANUARI*, Rp3.500 since 2005), pen ring on "NAIK" at "naik", stamp MULAI 1 JAN 2027 on "Januari".
scene((f, { S, D, w }) => {
  const K = F1.casefile;
  const T = K.T;
  const mono = "'JetBrains Mono',monospace";
  const art = F1.join(
    K.chip(f, { at: -20, x: 72, y: 250, text: "TARIF TRANSJAKARTA · 2027", teal: true }),
    K.title(f, { at: -20, y: 336, size: 116, lh: 0.98, html: `TARIF<br>TRANSJAKARTA<br><span style="position:relative;display:inline-block;color:${T.teal}">NAIK 1 JANUARI*${K.pen(f, { at: w("naik") + 2, x: -24, y: -4, w: 270, h: 118 })}</span>` }),
    K.box(f, { at: -20, x: 72, y: 722, html: `<div style="font:700 40px ${mono};color:${T.red};letter-spacing:2px">*PERTAMA SEJAK 2005</div>` }),
    K.stamp(f, { at: w("Januari"), x: 120, y: 820, rot: -6, text: "MULAI 1 JAN 2027", size: 68 }),
    K.card(f, { at: -20, x: 72, y: 980, w: 888, pad: "22px 34px", html: `<div style="display:flex;justify-content:space-between;align-items:center"><div><div style="font:700 24px ${mono};color:${T.ink2};letter-spacing:2px">TARIF SEKARANG</div><div style="font:700 60px/1.05 Oswald;margin-top:6px">Rp3.500</div></div>${K.icon("bus", 110, T.teal, 6)}<div style="text-align:right"><div style="font:700 24px ${mono};color:${T.ink2};letter-spacing:2px">TARIF BARU</div><div style="font:700 60px/1.05 Oswald;margin-top:6px;color:${T.teal}">BELUM ADA</div></div></div>` }),
    K.src(f, { at: -20, y: 1160, text: "Kompas · Metro TV · IDN Times · 3–4 Des 2026" }),
  );
  return F1.join(K.page(f, D, art, { slide: false }), K.head(f, D, { step: 1, label: "KLAIM" }), K.cast(S, f, [{ src: K.CAST.nisa, x: 200, y: 1200, w: 320, at: -20 }]));
});
