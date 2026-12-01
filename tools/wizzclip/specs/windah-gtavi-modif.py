# Windah GTA VI stream #15 (yt FqsOxDalo6U, 29 Nov 2026): Windah mods Jason's family SUV with "yang paling mahal" everything (24k gold mirrors and exhaust, top engine/nitro, seats), then crashes it into a car seconds after leaving the shop: "gue review nabrak mobil".
# Facecam-below layout, stream #15 cam (FACES['live15']). Cuts are in FILE seconds of windah-live15/stream-1955-2055.mp4 (h1, file t 0 = 19:55:46 WIB); the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each).
# Frame 0 = teaser (cut T): the hit car lying on its roof next to the gold-trimmed SUV (h1 15:08).
yt = 'FqsOxDalo6U'
layout = 'face'; face = 'live15'
# base[key] = (file second where the piece starts, its local second in source.mp4)
base = {'T': (907.8, 0.0), 'A': (364.6, 2.8), 'B': (442.4, 9.6), 'C': (486.3, 14.1), 'D': (847.0, 21.4), 'E': (898.4, 31.9)}
cuts = [
        ('T', 908.40, 910.00),     # h1 15:08: the flipped car beside the SUV (frame 0, teaser)
        ('A', 365.20, 370.80),     # h1 6:05: gold mirrors, 'spionnya gue kasih 24k gold ya ... nice, paling mahal'
        ('B', 443.00, 446.30),     # h1 7:23: exhaust, 'gue mau yang 24k gold, paling mahal'
        ('C', 486.90, 493.00),     # h1 8:07: achievement pop-up, 'nice, boost ... nitro yang paling mahal'
        ('D', 847.60, 851.20),     # h1 14:07: 'kursinya downgrade kocak, liat yang stock 100 dolar'
        ('D', 853.60, 856.95),     # h1 14:13: 'kursi gue lebih mahal kocak, udah paling mahal' (ends before the politician's name at 14:21)
        ('E', 899.00, 906.10),     # h1 14:59: 'yuk push misi dengan mobil baru ... handlingnya mantap', then the crash
        ('E', 909.30, 916.60),     # h1 15:09: 'lihat nabrak, gue review nabrak mobil ... gara-gara gue upgrade bumper ... langsung ancur' (skips the NPC's swear 906.4-907.9)
        ('E', 920.00, 921.40),     # h1 15:20: 'udah gue review ya'
        ]
hours = {'T': 1, 'A': 1, 'B': 1, 'C': 1, 'D': 1, 'E': 1}
hook = ('MODIF PALING MAHAL', 'LANGSUNG NABRAK')
_subs = [
 ('A', 365.34, 366.56, 'SPIONNYA GUE KASIH'),
 ('A', 366.58, 368.98, '<24K GOLD> YA'),
 ('A', 369.02, 370.75, 'NICE, <PALING MAHAL>'),
 ('B', 443.12, 444.74, 'GUE MAU YANG...'),
 ('B', 444.76, 446.25, '<24K GOLD>, PALING MAHAL'),
 ('C', 487.08, 488.96, '<ACHIEVEMENT>!'),
 ('C', 488.98, 490.50, 'NICE, BOOST'),
 ('C', 490.58, 492.30, 'NITRO <PALING MAHAL>'),
 ('C', 492.36, 492.98, 'NITRO <PALING MAHAL>'),
 ('D', 847.80, 849.30, 'KURSINYA <DOWNGRADE>'),
 ('D', 849.36, 851.15, 'YANG STOCK <100 DOLAR>'),
 ('D', 853.72, 855.90, 'KURSI GUE <LEBIH MAHAL>'),
 ('D', 855.98, 856.90, '<PALING MAHAL>'),
 ('E', 899.02, 899.82, 'YUK, PUSH MISI'),
 ('E', 899.84, 900.84, 'PAKAI <MOBIL BARU>'),
 ('E', 900.86, 903.70, 'HANDLINGNYA <MANTAP>'),
 ('E', 909.42, 910.64, 'LIHAT, <NABRAK>'),
 ('E', 910.68, 911.50, 'GUE REVIEW NABRAK'),
 ('E', 911.56, 912.62, 'GARA-GARA GUE'),
 ('E', 912.64, 914.20, '<UPGRADE BUMPER>'),
 ('E', 914.26, 915.24, 'NABRAK MOBIL'),
 ('E', 915.28, 916.55, 'LANGSUNG <ANCUR>'),
 ('E', 920.14, 921.35, 'UDAH GUE <REVIEW> YA')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('A', 365.20, 368.00, 'MODIF MOBIL KELUARGA')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-modif/source.mp4 (also Drive clip-src/windah-gtavi-modif.mp4): '
           '6 pieces (T 907.8-910.6, A 364.6-371.4, B 442.4-446.9, C 486.3-493.6, D 847.0-857.5, E 898.4-922.0) of windah-live15/stream-1955-2055.mp4 (h1) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h1 15:08, the flipped car); gold mirrors 'paling mahal' (6:05); 24k gold exhaust (7:23); achievement pop-up and the most expensive nitro (8:07); the seats 'kursi gue lebih mahal' (14:07-14:17); 'push misi dengan mobil baru', the crash, 'gue review nabrak mobil ... langsung ancur ... udah gue review ya' (14:59-15:21). Word timings from faster-whisper medium on the scan's boost.wav. "
         "CUT: 'Wah jir' (7:48), 'Anjir' (8:57, 10:14), 'Anjing' (10:21), a creator's name (9:08-9:38), a politician's name (14:21), the NPC's English swear after the crash (15:06-15:08). No guns or revealing outfits in frame.")
what = "Windah buys the most expensive of every mod for Jason's SUV, then crashes it into a car seconds after leaving the shop"
