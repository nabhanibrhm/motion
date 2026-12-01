# Part 1/3 of the "putus / bad ending" arc from Windah's GTA VI stream #16 (yt 1WWDTsOVT1g, 30 Nov 2026): chat says Jason and Lucia broke up; Windah prays they don't,
# reads Lucia's short texts ("jutek", "ciri-ciri orang selingkuh?"), Lucia walks past without a word at home, and he still insists "tetep true ending".
# Facecam-below layout, stream #16 cam (FACES['live16']). Cuts are in FILE seconds of windah-live16/stream-1932-2032.mp4 (h1, file t 0 = 19:32:46 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): Lucia passing Jason, "kok gak sapa-sapa?" (h1 52:02).
yt = '1WWDTsOVT1g'
layout = 'face'; face = 'live16'
tag = 'WINDAH BASUDARA · GTA VI · PART 1 DARI 3'
# base[key] = (file second where the piece starts, its local second in source.mp4)
base = {'T': (3122.15, 0.0), 'A': (186.35, 2.6), 'B': (280.35, 8.8), 'C': (298.45, 17.7), 'D': (1317.85, 21.5), 'E': (3122.1, 34.7), 'F': (3383.35, 42.9)}
cuts = [
        ('T', 3122.75, 3124.15),   # h1 52:02: 'kok gak sapa-sapa?' as Lucia walks past (frame 0, teaser)
        ('A', 186.95, 191.95),     # h1 3:07: 'gue mau liat akhir dari Jason dan Lucia, gue berdoa supaya nggak putus' (ends before a viewer's name)
        ('B', 280.95, 284.00),     # h1 4:41: 'pacaran masa balesnya emot-emot gitu doang' over the SMS screen
        ('B', 285.95, 288.65),     # h1 4:46: 'guys, ini udah berakhir ke bad ending gak?'
        ('C', 299.05, 301.60),     # h1 4:59: 'jutek-jutek banget cuy ngobrolnya'
        ('D', 1318.45, 1324.00),   # h1 21:58: Lucia's heart emoji, 'kita masih sayang satu sama lain guys ya'
        ('D', 1326.45, 1330.45),   # h1 22:06: 'tapi kok balesnya pendek-pendek, jutek... ciri-ciri orang selingkuh gak sih guys' (well before 'Anjir' at 22:56)
        ('E', 3122.70, 3129.70),   # h1 52:02: Lucia walks past at home, 'kok gak sapa-sapa? good evening, hello. kok gak ngomong? ngomong dong'
        ('F', 3383.95, 3394.10),   # h1 56:24: 'guys gak percaya gue, tetep best ending, tetep true ending ... lagi misi harus menjauh ... semua gara-gara gym ini'
        ]
hours = {'T': 1, 'A': 1, 'B': 1, 'C': 1, 'D': 1, 'E': 1, 'F': 1}
hook = ('JASON SAMA LUCIA', 'UDAH BAD ENDING?')
_subs = [
 ('A', 187.02, 188.20, 'GUE MAU LIAT'),
 ('A', 188.22, 189.95, 'AKHIR <JASON DAN LUCIA>'),
 ('A', 190.00, 190.70, 'GUE BERDOA'),
 ('A', 190.74, 191.90, 'SUPAYA <NGGAK PUTUS>'),
 ('B', 281.00, 282.55, 'PACARAN MASA BALESNYA'),
 ('B', 282.58, 283.95, '<EMOT-EMOT> GITU DOANG'),
 ('B', 286.08, 287.55, 'GUYS, INI UDAH BERAKHIR'),
 ('B', 287.58, 288.60, 'KE <BAD ENDING> GAK?'),
 ('C', 299.16, 300.72, '<JUTEK-JUTEK> BANGET, CUY'),
 ('C', 300.78, 301.55, 'NGOBROLNYA'),
 ('D', 1318.54, 1321.10, 'OH, TUH EMOT <LOVE>'),
 ('D', 1321.16, 1322.40, 'KITA MASIH <SAYANG>'),
 ('D', 1322.42, 1323.95, 'SATU SAMA LAIN, GUYS'),
 ('D', 1326.54, 1327.30, 'TAPI KOK BALESNYA'),
 ('D', 1327.34, 1328.85, '<PENDEK-PENDEK>, JUTEK'),
 ('D', 1328.90, 1330.40, 'CIRI-CIRI ORANG <SELINGKUH>?'),
 ('E', 3122.82, 3124.15, 'KOK GAK <SAPA-SAPA>?'),
 ('E', 3124.18, 3126.05, 'GOOD EVENING, HELLO'),
 ('E', 3126.10, 3127.50, 'KOK GAK <NGOMONG>?'),
 ('E', 3128.70, 3129.65, 'NGOMONG, DONG!'),
 ('F', 3384.06, 3385.60, 'GUYS, GAK PERCAYA GUE'),
 ('F', 3385.62, 3386.24, 'TETEP <BEST ENDING>'),
 ('F', 3386.26, 3387.10, 'TETEP <TRUE ENDING>'),
 ('F', 3387.14, 3388.90, 'YANG PENTING KELARIN MISI'),
 ('F', 3388.94, 3390.80, 'LAGI MISI, <HARUS MENJAUH>'),
 ('F', 3391.96, 3394.05, 'SEMUA GARA-GARA <GYM> INI')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('A', 186.95, 189.90, 'DRAMA JASON & LUCIA')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-putusarc1/source.mp4 (also Drive clip-src/windah-gtavi-putusarc1.mp4): '
           '7 pieces (T 3122.15-3124.75, A 186.35-192.55, B 280.35-289.25, C 298.45-302.25, D 1317.85-1331.05, E 3122.1-3130.3, F 3383.35-3394.7) of windah-live16/stream-1932-2032.mp4 (h1) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h1 52:02, Lucia walks past, 'kok gak sapa-sapa?'); 'gue berdoa supaya nggak putus' (3:07); the SMS screen, 'emot-emot doang ... udah bad ending gak? ... jutek-jutek banget' (4:41-5:01); Lucia's heart emoji, 'masih sayang ... ciri-ciri orang selingkuh?' (21:58-22:10); Lucia silent at home, 'ngomong dong' (52:02-52:09); 'tetep true ending ... semua gara-gara gym' (56:24-56:34). Word timings from faster-whisper medium. "
         "CUT: a viewer's name (3:12), 'Anjir' (22:56), the underwear wardrobe shot (54:40). No guns in the kept pieces; Lucia only in a tank top seen from behind.")
what = "Chat says Jason and Lucia broke up; Windah reads Lucia's short texts and her silent treatment at home, and still insists it's the true ending"
