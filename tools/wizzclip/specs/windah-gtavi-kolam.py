# Windah GTA VI stream #13 (yt Qi_ySF2S3ms, 27 Nov 2026): Jason jumps off a rooftop into a pool ("YOLO, mau rampok bank kok takut") and gets WASTED; Windah: a pool should break the fall, "di game lain aja gak mati".
# Facecam-below layout, stream #13 cam (FACES['live13']). Cuts are in FILE seconds of windah-live13/stream-2047-2147.mp4 (h2, file t 0 = 20:47 WIB); the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each).
# Frame 0 = teaser (cut T): the red WASTED screen with Windah's facepalm (h2 38:28).
yt = 'Qi_ySF2S3ms'
layout = 'face'; face = 'live13'
# base[key] = (file second where the piece starts, its local second in source.mp4)
base = {'T': (2307.4, 0.0), 'A': (2298.7, 2.8), 'B': (2354.1, 14.5), 'C': (2448.25, 18.4)}
cuts = [
        ('T', 2308.00, 2309.60),    # h2 38:28: WASTED, facepalm (frame 0, teaser)
        ('A', 2299.30, 2309.80),    # h2 38:19: 'satu, gak dalem ini, dua, tiga, go ... ready aja, YOLO ... mau rampok bank kok takut', the jump, hitting the pool edge, WASTED
        ('B', 2354.70, 2357.45),    # h2 39:14.7: 'eh gak masuk akal tuh, harusnya gak mati guys' (Lucia back on the roof; ends before 'Loh!')
        ('C', 2448.85, 2450.40),    # h2 40:48.9: 'harusnya gak mati guys, itu aneh' (loading art; starts after the rifle loading art, gone by 40:47)
        ('C', 2452.90, 2456.20),    # h2 40:52.9: 'tapi kekecewaan terbesar gue itu kolam renang harusnya gak mati men'
        ('C', 2456.22, 2468.70),    # h2 40:56.2: the water-bucket story, 'gak mati cuy ... ini entah kenapa mati men'
        ('C', 2469.10, 2472.15),    # h2 41:09: 'gue kecewa jujur, gue kecewa'
        ]
hours = {'T': 1, 'A': 1, 'B': 1, 'C': 1}
hook = ('LOMPAT KE KOLAM', 'MALAH WASTED')
_subs = [
 ('A', 2299.44, 2300.92, 'SATU, <GAK DALEM> INI'),
 ('A', 2300.96, 2302.24, 'DUA, TIGA, <GO>'),
 ('A', 2302.26, 2303.64, 'READY AJA, <YOLO>'),
 ('A', 2303.66, 2305.12, 'RAMPOK BANK <KOK TAKUT>'),
 ('B', 2354.78, 2356.60, 'EH, <GAK MASUK AKAL> TUH'),
 ('B', 2356.62, 2357.40, 'HARUSNYA <GAK MATI>'),
 ('C', 2448.92, 2450.38, 'HARUSNYA <GAK MATI>!'),
 ('C', 2452.96, 2454.78, 'KECEWA <TERBESAR> GUE'),
 ('C', 2454.80, 2456.18, '<KOLAM RENANG> KOK MATI'),
 ('C', 2456.26, 2457.50, 'DI GAME LAIN...'),
 ('C', 2457.52, 2458.24, 'GUE <LOMPAT TINGGI>'),
 ('C', 2458.26, 2460.66, 'AMBIL <EMBER AIR>, LOMPAT'),
 ('C', 2460.68, 2462.98, 'TARUH <EMBER AIR>'),
 ('C', 2463.00, 2466.50, '<GAK MATI>, CUY'),
 ('C', 2466.56, 2468.62, 'INI <ENTAH KENAPA> MATI'),
 ('C', 2469.16, 2470.80, 'GUE <KECEWA>, JUJUR'),
 ('C', 2470.82, 2472.10, 'GUE <KECEWA>!')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('A', 2299.40, 2302.20, 'NYOBA LOMPAT DARI ATAP')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-kolam/source.mp4 (also Drive clip-src/windah-gtavi-kolam.mp4): '
           '4 pieces (T 2307.4-2310.2, A 2298.7-2310.4, B 2354.1-2358.0, C 2448.25-2472.75) of windah-live13/stream-2047-2147.mp4 (h2) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h2 38:28, WASTED + facepalm); the countdown and jump, 'YOLO, mau rampok bank kok takut', hitting the pool edge, WASTED (h2 38:19-38:30); 'gak masuk akal, harusnya gak mati' (h2 39:15); the rant over the loading screen: 'kekecewaan terbesar gue itu kolam renang', the water-bucket story, 'gue kecewa' (h2 40:49-41:12). Word timings from faster-whisper medium on the scan's boost.wav. "
         "CUT: 'anjir' (h2 38:59), 'jadi kecancel anjir' (39:00), the rifle loading-screen art (40:32-40:47). The game named in the rant is spoken only; captions say 'game lain'. No guns, gore or revealing outfits in frame (WASTED is the red screen only).")
what = "Jason jumps off a rooftop into a pool and gets WASTED; Windah: 'harusnya gak mati, gue kecewa'"
