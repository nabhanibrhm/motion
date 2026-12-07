# Windah GTA VI stream #19 (yt qE2hvqUhBkM, 3 Dec 2026, "EPISODE TERAKHIR PLEASE DOAKAN GOOD ENDING"): the run-up to the finale. The sunset drive with
# '2 juta ... tabungan gua', the JASON & LUCIA progress screen (savings full: $2,000,000, love meter 4/4: 'mereka saling mencintai ... investasi untuk anak Tommy 2 juta'),
# the dusk drive to Lucretia Law Group and the STORY FINALE lock-in card: 'gue ready, gue siap banget ... aku sangat siap'.
# Facecam-below layout, stream #19 cam (FACES['live19']). Cuts are in FILE seconds of windah-live19/stream-2108-2208.mp4 (h3, file t 0 = 21:08 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): the STORY FINALE card + 'gue ready' (h3 25:09).
yt = 'qE2hvqUhBkM'
layout = 'face'; face = 'live19'
tag = 'WINDAH BASUDARA · GTA VI'
base = {'T': (1508.5, 0.0), 'A': (885.2, 3.1), 'B': (999.1, 13.8), 'C': (1479.4, 23.5), 'D': (1494.2, 29.7), 'E': (1508.2, 39.5)}
cuts = [
        ('T', 1509.10, 1511.00),   # 1 h3 25:09: STORY FINALE card, 'gue ready, gue siap banget' (frame 0, teaser)
        ('A', 885.80, 895.30),     # 2 h3 14:46: the red Emerus on the sunset boulevard, 'yaudahlah kita pake Emeros ini ... 2 juta, ada 2 juta gua tabungan gua' (after 'anjing' 14:33)
        ('B', 999.70, 1008.20),    # 3 h3 16:40: JASON & LUCIA progress screen (Hot Together 4/4, $2,000,000), 'mereka saling mencintai ... investasi untuk anak Tommy 2 juta' (torsos blurred)
        ('C', 1480.00, 1485.00),   # 4 h3 24:40: dusk drive under the overpass to Lucretia Law Group (no talk)
        ('D', 1494.80, 1503.40),   # 5 h3 24:55: STORY FINALE card, Windah reads it: 'kamu akan memasuki story final ... akan dikunci sampai story selesai'
        ('E', 1508.80, 1515.00),   # 6 h3 25:09: 'gue ready, gue siap banget, aku sangat siap' x3 (ends before the cutscene 25:15)
        ]
hours = {k: 3 for k in base}
hook = ('TABUNGAN 2 JUTA', 'STORY FINALE: AKU SIAP')
_subs = [
 ('A', 886.20, 887.80, 'YAUDAH, KITA PAKE INI'),
 ('A', 887.80, 888.70, 'KENCENG JALANNYA'),
 ('A', 893.10, 894.30, '<2 JUTA>, ADA 2 JUTA'),
 ('A', 894.30, 895.25, 'DI <TABUNGAN> GUA'),
 ('B', 999.85, 1001.05, 'INI GUE <DEG-DEGAN>'),
 ('B', 1001.05, 1002.40, 'MEREKA SALING <MENCINTAI>'),
 ('B', 1002.40, 1003.15, 'SATU SAMA LAIN'),
 ('B', 1005.80, 1007.10, 'INVESTASI BUAT ANAK'),
 ('B', 1007.10, 1008.15, '<TOMMY>, 2 JUTA'),
 ('D', 1495.50, 1497.20, 'KAMU AKAN MEMASUKI'),
 ('D', 1497.20, 1498.70, '<STORY FINALE>'),
 ('D', 1499.60, 1502.30, 'KEPUTUSANMU AKAN <DIKUNCI>'),
 ('D', 1502.30, 1503.35, 'SAMPAI STORY <SELESAI>'),
 ('E', 1509.20, 1510.85, 'GUE <READY>, GUE SIAP'),
 ('E', 1510.86, 1512.10, 'AKU <SANGAT SIAP>'),
 ('E', 1512.10, 1513.50, 'AKU SANGAT SIAP'),
 ('E', 1513.55, 1514.95, '<AKU SANGAT SIAP!>')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('A', 889.00, 892.80, 'EPISODE TERAKHIR'), ('B', 1003.20, 1005.80, 'TABUNGAN: $2.000.000'),
          ('C', 1480.00, 1485.00, 'MENUJU MISI TERAKHIR')]
# Lucia's sports crop top on the progress screen: blur both torsos from the chin down (faces and names stay visible)
blurs = {3: (640, 326, 620, 520, 0.0)}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-finale/source.mp4 (also Drive clip-src/windah-gtavi-finale.mp4): '
           '6 pieces (T 1508.5-1511.6, A 885.2-895.9, B 999.1-1008.8, C 1479.4-1485.6, D 1494.2-1504.0, E 1508.2-1515.6) '
           'of windah-live19/stream-2108-2208.mp4 (h3) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h3 25:09, STORY FINALE card, 'gue ready'); the sunset drive, '2 juta ... tabungan gua' (14:46-14:55); the JASON & LUCIA progress screen "
         "with the savings full, 'mereka saling mencintai ... investasi untuk anak Tommy 2 juta' (16:40-16:48); the dusk drive to Lucretia Law Group (24:40-24:45); the STORY FINALE card read aloud "
         "(24:55-25:03) and 'aku sangat siap' x3 (25:09-25:15). Word timings from faster-whisper medium. "
         "CUT: 'anjing deg-degan' (14:33), the ATM and Lucia's slung rifle (16:06-16:30), the save list, the cutscene with Lucia's crop top (25:15+). Progress-screen torsos blurred (crop top).")
what = "On the last stream Windah fills the 2-million savings, sees Jason and Lucia's love meter maxed and locks in the GTA 6 story finale: 'aku sangat siap'"
