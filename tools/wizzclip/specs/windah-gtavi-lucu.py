# Windah GTA VI: the funniest moments of the whole stream series (#1-#19) in one 46 s montage, beats in stream order, frame 0 = the kolam WASTED + facepalm teaser.
# Facecam-below layout on a NORMALIZED source: every piece was re-framed (scratchpad idea19/lucu/build.py) so the game sits at (0,0) 1504x846 and the facecam at
# FACES['live19'] (1552,572,368,276), whatever stream it came from (live1/live4/live5/live13/live15/live18/live19 rects scaled into that box; ganteng's letterboxed
# cutscene uses game crop (0,64,1488) before scaling). Cut times are in each piece's own source seconds: hour-file seconds for S1 (live1 stream-1944-2100), S5 (live5 h5
# stream-2316-0014), S18 (live18 h1 stream-2105-2205), S19 (live19 h3 stream-2108-2208) and P1 (live19 h4 stream-2208-2308); local seconds of the built clip sources for
# T/K (windah-gtavi-kolam), S4 (windah-gtavi-ganteng), M (windah-gtavi-modif) and Q1/Q2 (windah-gtavi-iq). Pieces padded 0.3 s each side.
yt = 'qE2hvqUhBkM'   # several streams; this is stream #19 (the url field needs one id)
layout = 'face'; face = 'live19'
tag = 'WINDAH BASUDARA · GTA VI'
base = {'T': (0, 0.0), 'S1A': (1777.8, 1.9), 'S1B': (1783.2, 5.9), 'S4': (0.25, 8.25), 'S5A': (2866.4, 11.4), 'S5B': (2872.9, 14.7), 'K': (6.0, 17.4),
        'M': (41.0, 25.3), 'Q1': (23.6, 29.7), 'Q2': (0, 32.6), 'S18': (2889.75, 35.5), 'S19A': (3124.9, 42.95), 'S19B': (3154.45, 46.25), 'P1': (2627.0, 50.3)}
cuts = [
        ('T', 0.10, 1.70),          # 1 teaser: kolam WASTED + Windah's facepalm (stream #13)
        ('S1A', 1778.10, 1781.50),  # 2 stream #1: 'kenapa jadi toko sepatu terus? kan udah tadi gue udah ke toko sepatu'
        ('S1B', 1783.50, 1785.25),  # 3 stream #1: 'kenapa jadi toko sepatu lagi?'
        ('S4', 0.55, 3.10),         # 4 stream #4: 'cuma di stream gue Jason-nya ganteng, setuju gak?'
        ('S5A', 2866.70, 2869.40),  # 5 stream #5: 'viralin guys! alien nyata di bumi!'
        ('S5B', 2873.20, 2875.30),  # 6 stream #5: 'bukan AI! bukan AI!'
        ('K', 6.30, 13.60),         # 7 stream #13: 'ready aja, YOLO, rampok bank kok takut' -> jump -> WASTED
        ('M', 41.30, 45.10),        # 8 stream #15: the crash right after the gold mods, 'lihat, nabrak, gue review nabrak'
        ('Q1', 23.90, 26.20),       # 9 stream #15: 'IQ dan ketenangan ya'
        ('Q2', 0.20, 2.60),         # 10 stream #15: ...the police car in the river
        ('S18', 2890.05, 2896.90),  # 11 stream #18: 'ibarat gue bangun pagi, minum air putih ... nah gue dikejar bintang tiga'
        ('S19A', 3125.20, 3127.90), # 12 stream #19: 'emang ada musik? harusnya ada musik di sini?'
        ('S19B', 3154.75, 3158.20), # 13 stream #19: 'still epic, still epic, for me still epic'
        ('P1', 2627.30, 2630.20),   # 14 stream #19: STORY COMPLETE, 'trofi emas, tapi Jason Lucia-nya mati'
        ]
hours = {k: 0 for k in base}
hook = ('MOMEN PALING LUCU', 'WINDAH MAIN GTA VI')
_subs = [
 ('S1A', 1778.24, 1778.94, 'KENAPA JADI'),
 ('S1A', 1778.96, 1779.80, 'TOKO SEPATU <TERUS>?'),
 ('S1A', 1779.82, 1780.72, 'KAN UDAH TADI GUE'),
 ('S1A', 1780.74, 1781.45, 'KE <TOKO SEPATU>'),
 ('S1B', 1783.60, 1784.20, 'KENAPA JADI'),
 ('S1B', 1784.22, 1785.20, 'TOKO SEPATU <LAGI>?'),
 ('S4', 0.70, 1.80, 'CUMA DI STREAM GUE'),
 ('S4', 1.90, 2.55, '<JASON-NYA GANTENG>'),
 ('S4', 2.58, 3.08, 'SETUJU GAK?'),
 ('S5A', 2866.84, 2867.90, '<VIRALIN> GUYS!'),
 ('S5A', 2868.08, 2869.38, 'ALIEN NYATA DI <BUMI>!'),
 ('S5B', 2873.30, 2875.25, '<BUKAN AI!>'),
 ('K', 6.36, 7.74, 'READY AJA, <YOLO>'),
 ('K', 7.76, 9.22, 'RAMPOK BANK <KOK TAKUT>'),
 ('M', 42.92, 44.14, 'LIHAT, <NABRAK>'),
 ('M', 44.18, 45.05, 'GUE REVIEW NABRAK'),
 ('Q1', 24.06, 26.10, '<IQ DAN KETENANGAN> YA'),
 ('S18', 2890.15, 2891.70, 'IBARAT GUE BANGUN PAGI'),
 ('S18', 2891.90, 2893.20, 'GUE MINUM <AIR PUTIH>'),
 ('S18', 2893.30, 2894.36, 'ORANG NORMAL'),
 ('S18', 2894.38, 2895.10, 'MINUM AIR PUTIH'),
 ('S18', 2895.40, 2896.85, 'NAH, GUE <DIKEJAR BINTANG 3>'),
 ('S19A', 3125.30, 3126.25, 'EMANG ADA <MUSIK>?'),
 ('S19A', 3126.30, 3127.20, 'EMANG ADA MUSIK'),
 ('S19A', 3127.22, 3127.85, 'HARUSNYA DI SINI?'),
 ('S19B', 3154.88, 3156.40, '<STILL EPIC>, STILL EPIC'),
 ('S19B', 3156.45, 3158.15, 'FOR ME <STILL EPIC>'),
 ('P1', 2627.40, 2628.10, '<TROFI EMAS>'),
 ('P1', 2628.14, 2630.15, 'TAPI JASON LUCIA-NYA <MATI>')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('S1A', 1778.10, 1781.50, 'STREAM #1'), ('S4', 0.55, 3.10, 'STREAM #4'), ('S5A', 2866.70, 2869.40, 'STREAM #5'),
          ('K', 6.30, 9.30, 'STREAM #13'), ('M', 41.30, 45.10, 'STREAM #15'), ('Q2', 0.20, 2.60, 'BEBERAPA DETIK KEMUDIAN'),
          ('S18', 2890.05, 2893.20, 'STREAM #18'), ('S19A', 3125.20, 3127.90, 'STREAM #19'), ('P1', 2627.30, 2628.10, 'ENDING')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-lucu/source.mp4 (also Drive clip-src/windah-gtavi-lucu.mp4): 14 re-framed pieces (scratchpad idea19/lucu/build.py; game 1504x846 at 0,0 and '
           'the facecam scaled into 1552,572,368,276) from live1 stream-1944-2100 (S1, Drive), windah-gtavi-ganteng (S4), live5 stream-2316-0014 (S5, Drive), windah-gtavi-kolam (T, K), '
           'windah-gtavi-modif (M), windah-gtavi-iq (Q1, Q2), windah-live18/stream-2105-2205 (S18), windah-live19/stream-2108-2208 (S19) and stream-2208-2308 (P1), joined in output order.')
beats = ("Beats in stream order after the frame-0 teaser (kolam WASTED + facepalm): stream #1 'toko sepatu lagi?'; #4 'Jason-nya ganteng'; #5 'alien nyata di bumi, bukan AI'; "
         "#13 'YOLO, rampok bank kok takut' -> WASTED; #15 the gold-modded car crash 'gue review nabrak'; #15 'IQ dan ketenangan ya' -> the police car in the river; "
         "#18 'orang normal minum air putih, gue dikejar bintang 3'; #19 'emang ada musik? ... still epic'; #19 STORY COMPLETE 'trofi emas tapi Jason Lucia-nya mati'. "
         "Word timings from faster-whisper medium (new pieces) and the posted specs' subs. Dropped: bigfoot (no bigfoot on screen), wibu (garage brand sign), "
         "the Leonida art card after STORY COMPLETE (a knife on the table, a beer bottle), the 'restart' line (blurred pause menu).")
what = "Windah's funniest moments across the whole GTA VI stream series, from the shoe-store running joke on stream #1 to the gold trophy for the bad ending on stream #19"
