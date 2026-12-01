# Windah GTA VI stream #15 (yt FqsOxDalo6U, 29 Nov 2026): Chapter 4 "The Impaler": after a failed try Windah stays calm ("ada solusi dari segala hal ... tenang"), escapes in the stolen police car, boasts "IQ dan ketenangan ya", then flies off a bridge into the river and restarts.
# Facecam-below layout, stream #15 cam (FACES['live15']). Cuts are in FILE seconds of windah-live15/stream-1955-2055.mp4 (h1, file t 0 = 19:55:46 WIB); the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each).
# Frame 0 = teaser (cut T): the police car in the river with its lights on (h1 36:00).
yt = 'FqsOxDalo6U'
layout = 'face'; face = 'live15'
# base[key] = (file second where the piece starts, its local second in source.mp4)
base = {'T': (2159.4, 0.0), 'A': (2045.2, 2.7), 'B': (2126.4, 12.8), 'C': (2148.9, 28.9)}
cuts = [
        ('T', 2160.00, 2161.50),   # h1 36:00: police car in the river, lights on (frame 0, teaser)
        ('A', 2045.80, 2054.75),   # h1 34:06: 'tunggu, tunggu! ada cara, ada solusi dari segala hal ini ... reload ... tenang'
        ('B', 2127.00, 2141.90),   # h1 35:27: 'itu doang coy, tinggal pindahin aja ... IQ dan ketenangan ya ... aduh, polisinya di...'
        ('C', 2149.60, 2153.70),   # h1 35:50: 'kalem, kalem, kalem ... epic moment' (starts after the game's swear at 35:47.5), off the bridge
        ('C', 2154.50, 2160.00),   # h1 35:54: the car in the water (skips Jason's 'shit' at 35:54.0)
        ('C', 2166.00, 2174.00),   # h1 36:06: smoke, 'eh restart gak sih? restart, restart!', pause menu, 'gue udah tau mobilnya'
        ]
hours = {'T': 1, 'A': 1, 'B': 1, 'C': 1}
hook = ('IQ DAN KETENANGAN', 'LANGSUNG RESTART')
_subs = [
 ('A', 2045.98, 2047.60, 'TUNGGU, TUNGGU!'),
 ('A', 2047.74, 2048.58, 'ADA CARA...'),
 ('A', 2048.62, 2049.48, 'ADA <SOLUSI>'),
 ('A', 2049.50, 2050.40, 'DARI SEGALA HAL'),
 ('A', 2052.84, 2054.72, 'RELOAD... <TENANG>'),
 ('B', 2127.32, 2128.54, 'ITU DOANG, COY'),
 ('B', 2128.58, 2130.00, 'TINGGAL <PINDAHIN> AJA'),
 ('B', 2131.20, 2133.10, 'GANTI BAJU, GANTI BAJU'),
 ('B', 2134.06, 2135.70, 'GANTI-GANTI DULU'),
 ('B', 2135.74, 2136.90, 'BISA, TURUN'),
 ('B', 2137.66, 2139.60, '<IQ DAN KETENANGAN> YA'),
 ('B', 2140.34, 2141.85, 'ADUH, <POLISINYA>...'),
 ('C', 2149.88, 2151.60, '<KALEM>, KALEM, KALEM'),
 ('C', 2151.70, 2152.80, '<EPIC MOMENT>'),
 ('C', 2168.90, 2169.80, 'EH, <RESTART> GAK SIH?'),
 ('C', 2169.84, 2172.00, '<RESTART>, RESTART!'),
 ('C', 2172.48, 2173.95, 'GUE UDAH TAU <MOBILNYA>')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('A', 2045.80, 2048.60, 'MISI KABUR DARI POLISI')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-iq/source.mp4 (also Drive clip-src/windah-gtavi-iq.mp4): '
           '4 pieces (T 2159.4-2162.1, A 2045.2-2055.3, B 2126.4-2142.5, C 2148.9-2174.6) of windah-live15/stream-1955-2055.mp4 (h1) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h1 36:00, the police car in the river); 'ada solusi dari segala hal ... tenang' after the failed try (34:06); the escape and the boast 'itu doang coy ... IQ dan ketenangan ya' (35:27-35:41); 'kalem, kalem ... epic moment', off the bridge into the river (35:50-36:00); 'restart gak sih? restart!' with the pause menu (36:08-36:14). Word timings from faster-whisper medium on boost.wav (English pass for the game lines). "
         "CUT: the game's English swear (35:47.5), Jason's 'shit' (35:54), the chase 34:15-35:27 (police lights, no gunfire seen). No guns drawn in the kept pieces.")
what = "Windah boasts 'IQ dan ketenangan' after escaping in a stolen police car, then flies off a bridge into the river and restarts"
