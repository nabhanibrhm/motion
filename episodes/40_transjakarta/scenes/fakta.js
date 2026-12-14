// Fakta: nominal not set (Rp5.000 only a proposal) -> comment question -> free groups 15 -> 21 incl. job seekers (KTP DKI).
scene((f, { S, D, w }) => {
  const K = F1.casefile;
  const T = K.T;
  const mono = "'JetBrains Mono',monospace";
  const a2 = w("Kalau") - 6;
  const a3 = w("Kabar") - 4;
  const one = F1.join(
    K.kicker(f, { at: -10, out: a2, text: "NOMINALNYA" }),
    K.title(f, { at: -10, out: a2, y: 300, size: 100, html: `BERAPA?<br><span style="color:${T.teal}">BELUM DITETAPKAN</span>` }),
    K.card(f, { at: w("lima") - 4, out: a2, x: 72, y: 560, w: 888, pad: "24px 32px", html: `<div style="font:700 24px ${mono};color:${T.ink2};letter-spacing:2px">USULAN DEWAN TRANSPORTASI KOTA</div><div style="font:700 72px/1.05 Oswald;margin-top:6px">Rp5.000</div>` }),
    f >= a2 ? "" : K.stamp(f, { at: w("usulan") + 2, x: 470, y: 640, rot: -8, text: "BELUM KEPUTUSAN", size: 52 }),
    K.card(f, { at: w("keputusan") - 4, out: a2, x: 72, y: 820, w: 888, bg: T.ink, pad: "22px 32px", html: `<div style="font:700 50px/1.1 Oswald;color:${T.paper}">TARIF Rp3.500 <span style="color:${T.onInkA}">BERLAKU SEJAK 2005</span></div>` }),
  );
  const chip = (txt, on) => `<div style="flex:1;text-align:center;font:700 46px/1 Oswald;padding:22px 0;border:5px solid ${T.ink};border-radius:12px;background:${on ? T.teal : T.card};color:${on ? T.paper : T.ink}">${txt}</div>`;
  const ask = F1.join(
    K.card(f, { at: a2, out: a3, x: 72, y: 340, w: 888, pad: "30px 34px", html: `<div style="font:700 24px ${mono};color:${T.teal};letter-spacing:2px">PERTANYAAN UNTUKMU</div><div style="font:700 74px/1 Oswald;margin-top:8px">KALAU JADI Rp5.000, TETAP NAIK?</div><div style="display:flex;gap:20px;margin-top:26px">${chip("TETAP", true)}${chip("PINDAH", false)}${chip("LIHAT DULU", false)}</div>` }),
    K.card(f, { at: w("komentar") - 6, out: a3, x: 72, y: 860, w: 888, bg: T.ink, pad: "22px 32px", html: `<div style="font:700 56px/1.05 Oswald;color:${T.paper}">TULIS DI <span style="color:${T.onInkA}">KOMENTAR</span></div>` }),
  );
  const gratis = F1.join(
    K.kicker(f, { at: a3, text: "YANG GRATIS" }),
    K.tile(f, { at: w("golongan") - 4, x: 72, y: 300, w: 888, h: 220, num: "GOLONGAN GRATIS", icon: "serikat", big: "15 → 21", bigSize: 96 }),
    K.card(f, { at: w("pencari") - 4, x: 72, y: 570, w: 888, pad: "24px 32px", html: `<div style="font:700 24px ${mono};color:${T.ink2};letter-spacing:2px">GOLONGAN BARU</div><div style="font:700 64px/1.05 Oswald;margin-top:6px;color:${T.teal}">PENCARI KERJA</div><div style="font:600 26px/1.4 ${mono};color:${T.ink2};margin-top:6px">KTP Jakarta · selama masa mencari kerja</div>` }),
    K.chip(f, { at: w("Jakarta") + 4, x: 72, y: 820, text: "BERLAKU JUGA DI MRT & LRT JAKARTA", teal: true }),
  );
  const at = { x: 200, y: 1200, w: 320 };
  const art = F1.join(one, ask, gratis, f < a3 ? K.src(f, { at: -10, y: 1160, text: "Kompas · Berita Tambang · Koran Manado" }) : K.src(f, { at: a3, y: 1160, text: "Kompas Travel · Media Indonesia · Medcom · detik" }));
  return F1.join(K.page(f, D, art), K.head(f, D, { step: 2, label: "BUKTI 1 · TARIFNYA" }), K.cast(S, f, [{ src: K.CAST.muklis, ...at }, { src: K.CAST.nisa, ...at }, { src: K.CAST.muklis, ...at }]));
});
