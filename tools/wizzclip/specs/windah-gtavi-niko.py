# Windah GTA VI stream #18 (yt mQ7Hd8780zU, 2 Dec 2026): Niko Bellic, the hero of GTA IV, walks into Giorgio's office ("Well, look who it is ... it's been a long time")
# and Windah sits with both hands on his head through the whole scene: "Niko Bellic, my brother!", the lost two-billion-dollar shipment, and Niko pulling a pistol on Giorgio.
# Facecam-below layout, stream #18 cam (FACES['live18']). Cuts are in FILE seconds of windah-live18/stream-2305-0004.mp4 (h3, file t 0 = 23:05 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): Niko close-up + Windah's hands on his head (h3 51:56).
# User (3 Dec): swears beeped, blur only where Giorgio's genitals show (cut C, h3 51:42.3-51:43.8), the pistol may stay.
yt = 'mQ7Hd8780zU'
layout = 'face'; face = 'live18'
tag = 'WINDAH BASUDARA · GTA VI'
base = {'T': (3115.4, 0.0), 'A': (3090.2, 3.2), 'B': (3098.6, 12.8), 'C': (3101.7, 17.1), 'D': (3103.2, 19.8), 'E': (3107.8, 22.6), 'F': (3121.4, 37.3), 'G': (3218.9, 52.5)}
cuts = [
        ('T', 3116.00, 3118.00),   # 1 h3 51:56: Niko close-up, Windah both hands on his head (frame 0, teaser)
        ('A', 3090.80, 3099.20),   # 2 h3 51:31: Niko walks in, 'Well, look who it is ... it's been a long time'
        ('B', 3099.20, 3102.30),   # 3 h3 51:39: Niko at the desk behind Giorgio (back view), 'Giorgio, cover your ...' (beeped)
        ('C', 3102.30, 3103.80),   # 4 h3 51:42: wide shot, Giorgio standing naked: genitals blurred
        ('D', 3103.80, 3105.40),   # 5 h3 51:44: dark shot, Giorgio: 'Niko Bellic, my brother!' (groin below the gameplay crop)
        ('E', 3108.40, 3121.90),   # 6 h3 51:48: 'good to see you ... what's up, bro?' / Niko: 'There's only one reason I would come here. You really f- up' (beeped)
        ('F', 3122.00, 3136.00),   # 7 h3 52:02: 'is it about the shipment? ... we're gonna get it back' / 'Two billion dollars' / 'it's too f- late' (beeped)
        ('G', 3219.50, 3223.00),   # 8 h3 53:39: Giorgio on the floor, Niko's pistol, 'Niko, please, I beg you'
        ]
hours = {k: 3 for k in base}
hook = ('WINDAH SPEECHLESS', 'LIHAT NIKO BELLIC DARI GTA 4')
beeps = [('B', 3101.70, 3102.30), ('C', 3102.30, 3102.85), ('E', 3121.10, 3121.80), ('F', 3135.20, 3135.80)]
subs = []
labels = [('T', 3116.00, 3118.00, 'NIKO BELLIC (GTA 4)'), ('A', 3093.40, 3098.60, 'NIKO: LIHAT SIAPA INI ... UDAH LAMA YA'),
          ('D', 3103.80, 3105.40, 'GIORGIO: NIKO BELLIC, SAUDARAKU!'), ('E', 3115.90, 3119.00, 'NIKO: CUMA ADA SATU ALASAN GUE KE SINI'),
          ('F', 3127.90, 3130.20, 'KIRIMAN 2 MILIAR DOLAR'), ('G', 3219.50, 3223.00, 'GIORGIO: NIKO, AKU MOHON!')]
blurs = {4: (220, 240, 1280, 460, 0.0)}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-niko/source.mp4 (also Drive clip-src/windah-gtavi-niko.mp4): '
           '8 pieces (T 3115.4-3118.6, A 3090.2-3099.8, B 3098.6-3102.9, C 3101.7-3104.4, D 3103.2-3106.0, E 3107.8-3122.5, F 3121.4-3136.6, G 3218.9-3223.6) '
           'of windah-live18/stream-2305-0004.mp4 (h3) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h3 51:56, Niko close-up and Windah's hands on his head); Niko walks in, 'Well, look who it is' (51:31-51:39); 'cover your ...' and the naked Giorgio, "
         "blurred (51:39-51:44); 'Niko Bellic, my brother!' (51:44); the shipment talk, 'you really f- up ... two billion dollars ... too f- late' (51:48-52:16); Niko's pistol, 'Niko, please, I beg you' (53:39-53:43). "
         "Word timings from faster-whisper medium (English). Swears beeped: 'balls' 51:42, 'fucked' 52:01, 'fucking' 52:15. "
         "CUT: 52:16-53:39 (more swearing, drug and killing lines). The game subtitle bar sits below the gameplay crop. Windah says nothing; his reaction is the hands-on-head facecam.")
what = "Niko Bellic from GTA IV shows up in GTA VI and Windah is left speechless with both hands on his head"
