# Part 3/3 of the "putus / bad ending" arc from Windah's GTA VI stream #16 (yt 1WWDTsOVT1g, 30 Nov 2026): Windah explains to chat that the distance is Raul's order, not a breakup;
# Lucia texts Jason ("so sweet banget"), and at home they're back together in bed: "akur lagi nih ... cium-ciuman ... aman, ini gak putus".
# Facecam-below layout, stream #16 cam (FACES['live16']). Cuts are in FILE seconds of windah-live16/stream-2332-0032.mp4 (h5, file t 0 = 23:32:46 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): the two in bed in the morning (h5 33:57).
yt = '1WWDTsOVT1g'
layout = 'face'; face = 'live16'
tag = 'WINDAH BASUDARA · GTA VI · PART 3 DARI 3'
base = {'T': (2036.8, 0.0), 'A': (83.4, 2.6), 'B': (1617.4, 18.3), 'C': (1980.2, 22.5), 'D': (2023.0, 28.4), 'E': (2036.7, 39.2)}
cuts = [
        ('T', 2037.40, 2038.80),   # h5 33:57: Jason and Lucia in bed in the morning (frame 0, teaser; 2035-2037.3 is an exterior shot)
        ('A', 84.00, 86.75),       # h5 1:24: 'banyak banget bocil yang asbun, sotoy banget loh'
        ('A', 90.40, 98.45),       # h5 1:30: 'gimana bilangin ya bocil-bocil ini ... harus make distance kan, Raul yang ngomong, gak ada hubungan sama putus' (well before 'idiot' at 1:57)
        ('B', 1618.00, 1621.00),   # h5 26:58: after Lucia's text, 'dia ngabarin loh, so sweet banget' (skips 'ngajak tidur' at 26:51-26:55; ends before the swear at 27:06)
        ('C', 1980.80, 1985.50),   # h5 33:01: bedroom, 'jangan main handphone kalau udah saatnya istirahat ... eh, akur lagi nih!'
        ('D', 2023.60, 2033.15),   # h5 33:44: 'tuh sayang-sayangan, tuh cium-ciuman' (TV, then the two in bed at night from 33:50; ends at the cut to the exterior, 33:53.2)
        ('E', 2037.30, 2041.30),   # h5 33:57: the two in bed in the morning, '...aman, ini gak putus, ini gak putus'
        ]
hours = {'T': 5, 'A': 5, 'B': 5, 'C': 5, 'D': 5, 'E': 5}
hook = ('KATA BOCIL PUTUS', 'NIH MALAH MESRA')
_subs = [
 ('A', 84.00, 85.28, 'BANYAK BANGET BOCIL'),
 ('A', 85.30, 86.70, 'YANG <ASBUN>, SOTOY'),
 ('A', 90.44, 91.22, 'GIMANA BILANGIN YA'),
 ('A', 91.26, 92.20, 'BOCIL-BOCIL INI'),
 ('A', 93.02, 94.35, 'EMANG HARUS <BERPISAH>'),
 ('A', 94.38, 95.84, 'HARUS <MAKE DISTANCE>'),
 ('A', 95.88, 96.95, 'RAUL YANG NGOMONG'),
 ('A', 97.20, 98.40, 'GAK ADA HUBUNGAN SAMA <PUTUS>'),
 ('B', 1619.66, 1620.42, 'DIA <NGABARIN>, LOH'),
 ('B', 1620.44, 1620.95, '<SO SWEET> BANGET'),
 ('C', 1981.00, 1982.18, 'JANGAN MAIN HANDPHONE'),
 ('C', 1982.20, 1983.50, 'UDAH SAATNYA ISTIRAHAT'),
 ('C', 1984.10, 1985.45, 'EH, <AKUR LAGI> NIH!'),
 ('D', 2023.78, 2027.00, 'TUH, <SAYANG-SAYANGAN>'),
 ('D', 2027.34, 2028.55, 'TUH, <CIUM-CIUMAN>'),
 ('E', 2037.32, 2038.70, 'AMAN, AMAN'),
 ('E', 2038.80, 2040.20, 'INI <GAK PUTUS>'),
 ('E', 2040.28, 2041.25, 'INI GAK PUTUS!')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('A', 84.00, 86.70, 'KATA CHAT: UDAH PUTUS')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-putusarc3/source.mp4 (also Drive clip-src/windah-gtavi-putusarc3.mp4): '
           '6 pieces (T 2036.8-2039.4, A 83.4-99.1, B 1617.4-1621.6, C 1980.2-1986.1, D 2023.0-2033.8, E 2036.7-2041.9) of windah-live16/stream-2332-0032.mp4 (h5) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h5 33:57, the two in bed in the morning); 'bocil asbun ... harus make distance, Raul yang ngomong, gak ada hubungan sama putus' (1:24-1:38); Lucia's text, 'so sweet banget' (26:58-27:01); the bedroom, 'akur lagi nih ... sayang-sayangan ... cium-ciuman', the two in bed (33:01-33:54); 'aman, ini gak putus' over the morning bed shot (33:57-34:01). Word timings from faster-whisper medium. "
         "CUT: 'idiot' (1:57), 'ngajak tidur' (26:51-26:55), the swear at 27:06. The bed scene is dark and covered (blanket, shoulders only).")
what = "Windah tells chat the distance is a mission order, not a breakup, then Jason and Lucia end up cuddling in bed: 'aman, ini gak putus'"
