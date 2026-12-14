// Sisi: six new free groups still wait for technical rules -> Rp1 on 24, 25, 31 Dec and 1 Jan (TransJakarta, MRT, LRT Jakarta), KRL not included.
scene((f, { S, D, w }) => {
  const K = F1.casefile;
  const T = K.T;
  const mono = "'JetBrains Mono',monospace";
  const a2 = w("Sebelum") - 4;
  const one = F1.join(
    K.kicker(f, { at: -10, out: a2, text: "YANG BELUM JELAS" }),
    K.title(f, { at: w("aturan") - 4, out: a2, y: 300, size: 96, html: `6 GOLONGAN BARU:<br><span style="color:${T.teal}">ATURAN MENYUSUL</span>` }),
    K.card(f, { at: w("daftarnya") - 4, out: a2, x: 72, y: 560, w: 888, pad: "24px 32px", html: `<div style="font:700 24px ${mono};color:${T.ink2};letter-spacing:2px">CARA DAFTAR & BUKTI PENCARI KERJA</div><div style="font:700 64px/1.05 Oswald;margin-top:6px;color:${T.red}">BELUM DIUMUMKAN</div>` }),
  );
  const cal = `<div style="position:absolute;left:72px;top:410px;width:888px;height:420px">${K.calendar(f, { x: 0, y: 0, w: 560, month: "DESEMBER 2026", first: 14, last: 31, ring: [24, 25, 31], ringAt: w("dua", 1), note: "+ 1 JANUARI 2027" })}</div>`;
  const bonus = F1.join(
    K.kicker(f, { at: a2, text: "BONUS LIBUR" }),
    K.title(f, { at: w("bonus") - 2, y: 280, size: 100, html: `CUMA <span style="color:${T.teal}">Rp1</span>` }),
    f >= a2 ? cal : "",
    K.card(f, { at: w("Januari") - 2, x: 72, y: 780, w: 888, pad: "20px 30px", html: `<div style="font:700 44px/1.1 Oswald">TRANSJAKARTA · MRT · LRT JAKARTA</div>` }),
    K.stamp(f, { at: w("KRL"), x: 180, y: 930, rot: -6, text: "KRL TIDAK TERMASUK", size: 54 }),
  );
  const at = { x: 200, y: 1200, w: 320 };
  const art = F1.join(one, bonus, f < a2 ? K.src(f, { at: -10, y: 1160, text: "Metro TV · Medcom · 2026" }) : K.src(f, { at: a2, y: 1160, text: "Kompas · ANTARA · Kontan · Pikiran Rakyat" }));
  return F1.join(K.page(f, D, art), K.head(f, D, { step: 3, label: "BUKTI 2 · YANG BELUM JELAS" }), K.cast(S, f, [{ src: K.CAST.nisa, ...at }, { src: K.CAST.muklis, ...at }]));
});
