# Windah GTA VI stream #17 (yt R8qAK6u_o9Y, 1 Dec 2026): a seaplane in a storm ("epic, petir ... gampang banget ini misi"), a grass landing, a selfie
# ("Jason terganteng di Indonesia"), then the free-fall jump from the yellow plane and the parachute onto the warehouse roof; later Windah asks
# for exactly this: "klip ya, bikin epic moment ... yang tadi gue parasut terus merampok diem-diem".
# Facecam-below layout, stream #17 cam (FACES['live17']). Cuts are in FILE seconds of windah-live17/stream-2149-2249.mp4 (h2, file t 0 = 21:49:37 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): the orange canopy opening over the docks (h2 10:37).
yt = 'R8qAK6u_o9Y'
layout = 'face'; face = 'live17'
tag = 'WINDAH BASUDARA · GTA VI'
base = {'T': (636.4, 0.0), 'A': (109.4, 3.2), 'B': (313.9, 9.3), 'C': (323.4, 13.4), 'D': (405.7, 20.6), 'E': (620.4, 24.6), 'F': (633.4, 28.8),
        'G': (1328.3, 39.3), 'H': (1334.9, 43.1), 'I': (1342.2, 47.2)}
cuts = [
        ('T', 637.00, 639.00),     # 1 h2 10:37: the orange canopy opens over the docks (frame 0, teaser)
        ('A', 110.00, 114.90),     # 2 h2 1:50: seaplane in the storm, 'epic, petir ... oke kita ambil ujung ya ... ya elah gampang banget ini misi guys' (after 'ah, jeer' at ~1:48)
        ('B', 314.50, 317.40),     # 3 h2 5:14: approach over the hills, 'gue mendarat sini lah, nanti tinggal kita setir aja'
        ('C', 324.00, 330.00),     # 4 h2 5:24: the seaplane touches down on the grass strip, 'tinggal diputar aja nih'
        ('D', 406.30, 409.10),     # 5 h2 6:46: the selfie, 'ini Jason terganteng kayaknya di Indonesia, men'
        ('E', 621.00, 624.00),     # 6 h2 10:21: the yellow plane over the city, Jason jumps out
        ('F', 634.00, 643.30),     # 7 h2 10:34: free fall over the harbour, canopy opens, lands on the warehouse roof (ends before the guard on the roof at 10:44)
        ('G', 1328.90, 1331.50),   # 8 h2 22:09: 'eh guys, klip ya, nanti dibikin epic moment' (save menu)
        ('H', 1335.45, 1338.40),   # 9 h2 22:15: 'yang tadi gue yang parasut, terus gue merampok diem-diem' (skips the song-app line at 22:14)
        ('I', 1342.75, 1345.60),   # 10 h2 22:23: 'parasut kita, 83%, alhamdulillah' (ends before the campaign-name chant at 22:31)
        ]
hours = {k: 2 for k in base}
hook = ('WINDAH MINTA DICLIP', 'LANDING PARASUT EPIC')
_subs = [
 ('A', 110.65, 111.40, 'EPIC, <PETIR>!'),
 ('A', 111.45, 112.65, 'OKE, KITA AMBIL UJUNG'),
 ('A', 112.90, 114.20, 'YA ELAH, <GAMPANG BANGET>'),
 ('A', 114.25, 114.85, 'INI MISI, GUYS'),
 ('B', 314.55, 315.60, 'GUE <MENDARAT> SINI LAH'),
 ('B', 315.95, 317.30, 'TINGGAL KITA SETIR AJA'),
 ('C', 326.40, 327.75, 'TINGGAL <DIPUTAR> AJA NIH'),
 ('D', 406.30, 407.55, 'INI JASON <TERGANTENG>'),
 ('D', 407.60, 409.05, 'KAYAKNYA DI INDONESIA, MEN'),
 ('G', 1328.95, 1329.55, 'EH, GUYS'),
 ('G', 1329.60, 1331.45, '<KLIP> YA, BIKIN <EPIC MOMENT>'),
 ('H', 1335.50, 1337.00, 'YANG TADI GUE <PARASUT>'),
 ('H', 1337.00, 1338.35, 'TERUS MERAMPOK <DIEM-DIEM>'),
 ('I', 1342.80, 1344.75, 'PARASUT KITA, <83%>'),
 ('I', 1344.80, 1345.55, 'ALHAMDULILLAH!')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('E', 621.00, 624.00, 'LONCAT DARI PESAWAT'), ('F', 636.00, 639.50, 'PARASUT DIBUKA')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-parasut/source.mp4 (also Drive clip-src/windah-gtavi-parasut.mp4): '
           '10 pieces (T 636.4-639.6, A 109.4-115.5, B 313.9-318.0, C 323.4-330.6, D 405.7-409.7, E 620.4-624.6, F 633.4-643.9, G 1328.3-1332.1, H 1334.9-1339.0, I 1342.2-1346.2) '
           'of windah-live17/stream-2149-2249.mp4 (h2) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h2 10:37, the canopy opens); the seaplane in the storm, 'epic, petir ... gampang banget ini misi' (1:50-1:55); the grass landing (5:14-5:30); "
         "the selfie, 'Jason terganteng di Indonesia' (6:46); the jump from the yellow plane and the parachute onto the warehouse roof (10:21-10:43); Windah's request, 'klip ya, bikin epic moment ... "
         "yang tadi gue parasut, terus merampok diem-diem ... 83%, alhamdulillah' (22:09-22:25). Word timings from faster-whisper medium. "
         "CUT: 'ah, jeer' (1:48), the guard lying on the roof and the robbery after 10:44, the song-app line (22:14), 'lempar botol' (22:18), the campaign-name chant (22:31).")
what = "Windah pulls off a stormy seaplane flight, a grass landing and a parachute jump onto a roof, then asks chat to clip it as an epic moment"
