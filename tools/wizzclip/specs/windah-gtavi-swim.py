# Windah GTA VI stream #19 (yt qE2hvqUhBkM, 3 Dec 2026, the final episode): the second ending. After the bad ending he replays the last choice and picks
# "SWIM FOR IT": Jason and Lucia jump off the bridge, Lucia gets away, Jason is caught and jailed, Lucia raises Tommy, "two years later" Abe pays the
# $2,500,000 ("minus 2,5 juta") and Jason walks out free to Lucia and Tommy ("keluarga cemara").
# Facecam-below layout, stream #19 cam (FACES['live19']). Cuts are in FILE seconds of windah-live19/stream-2308-0002.mp4 (h5, file t 0 = 23:08 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): the reunion hug, Windah laughing (h5 42:32).
# Every credits card (real names) between the ending shots is left out; the arrest on the bridge (37:45-38:10) is left out.
yt = 'qE2hvqUhBkM'
layout = 'face'; face = 'live19'
tag = 'WINDAH BASUDARA · GTA VI'
base = {'T': (2551.9, 0.0), 'A': (2137.4, 3.2), 'B': (2253.0, 9.0), 'C': (2263.6, 16.6), 'D': (2315.2, 19.8), 'E': (2387.0, 24.2),
        'F': (2397.3, 27.4), 'G': (2405.9, 31.1), 'H': (2435.4, 38.6), 'I': (2508.9, 43.6), 'J': (2543.6, 50.7), 'K': (2550.4, 55.7)}
cuts = [
        ('T', 2552.50, 2554.50),   # 1 h5 42:32: Jason hugs Lucia, Tommy beside them, Windah laughing (frame 0, teaser)
        ('A', 2138.00, 2142.60),   # 2 h5 35:38: black-and-white freeze, prompt SWIM FOR IT / NO SURRENDER, 'guys, swim for it or no surrender!' (before the pause menu 35:42.7)
        ('B', 2253.60, 2260.00),   # 3 h5 37:33: at the railing, aerial over the water, 'tiga, dua, satu ... jump', hands joined, the jump (before the wide shot with the police line 37:41)
        ('C', 2264.20, 2266.20),   # 4 h5 37:44: Lucia in the water, looking up (Jason's arrest 37:46+ left out)
        ('D', 2315.80, 2319.00),   # 5 h5 38:35: the mugshot, VICE-DALE POLICE DEPARTMENT (after the credits card 38:30-38:35)
        ('E', 2387.60, 2389.60),   # 6 h5 39:47: prison canteen, 'Jason di penjara bener' (before the brawl 39:50)
        ('F', 2397.90, 2400.40),   # 7 h5 39:58: the garden through the porch, 'Tommy, Tommy punya orang tua' (after the credits card 39:54-39:57)
        ('G', 2406.50, 2412.80),   # 8 h5 40:06: baby Tommy with the volleyball, Windah hands on head, 'Tommy, oh my God, Tommy ... dengan uang 2 juta' (credits at 40:16)
        ('H', 2436.00, 2439.80),   # 9 h5 40:36: TWO YEARS LATER, '2 tahun kemudian' (credits fade out at 40:35.5)
        ('I', 2509.50, 2515.40),   # 10 h5 41:49: Abe 'It's done', the phone with -$2,500,000, Lucia; 'itu sudah selesai ... minus 2,5 juta' (credits at 41:58)
        ('J', 2544.20, 2548.00),   # 11 h5 42:24: Jason walks out of the prison, 'Jason bebas gak?', Lucia and Tommy waiting (credits end 42:23)
        ('K', 2551.00, 2556.50),   # 12 h5 42:31: Jason reaches them and hugs Lucia, 'Jason, Tommy dan Lucia, keluarga cemara' (ends before 'anjir' 42:37.5)
        ]
hours = {k: 5 for k in base}
hook = ('PILIH SWIM FOR IT', 'JASON DIPENJARA 2 TAHUN')
_subs = [
 ('A', 2139.70, 2140.85, 'GUYS, <SWIM FOR IT>'),
 ('A', 2140.88, 2142.55, 'OR NO SURRENDER!'),
 ('B', 2254.40, 2257.45, 'TIGA, DUA, SATU...'),
 ('B', 2257.50, 2258.80, '<LONCAT!>'),
 ('E', 2387.80, 2389.55, 'JASON DI <PENJARA> BENERAN'),
 ('F', 2398.00, 2400.35, 'TOMMY PUNYA <ORANG TUA>'),
 ('G', 2406.70, 2411.30, 'TOMMY, OH MY GOD, TOMMY!'),
 ('G', 2411.40, 2412.75, 'DENGAN UANG <2 JUTA>'),
 ('H', 2438.30, 2439.75, '<2 TAHUN> KEMUDIAN'),
 ('I', 2509.65, 2511.80, 'ITU SUDAH SELESAI'),
 ('I', 2513.00, 2515.35, '<MINUS 2,5 JUTA>'),
 ('J', 2544.45, 2546.00, 'JASON <BEBAS>?!'),
 ('K', 2553.20, 2555.25, 'JASON, TOMMY DAN LUCIA'),
 ('K', 2555.30, 2556.45, '<KELUARGA CEMARA>')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('A', 2138.00, 2142.60, 'PILIHAN TERAKHIR'), ('C', 2264.20, 2266.20, 'LUCIA LOLOS, JASON KETANGKAP'),
          ('D', 2315.80, 2319.00, 'JASON MASUK PENJARA'), ('I', 2509.50, 2513.00, 'ABE: UDAH BERES'), ('J', 2546.10, 2548.00, 'JASON BEBAS!')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-swim/source.mp4 (also Drive clip-src/windah-gtavi-swim.mp4): '
           '12 pieces (T 2551.9-2555.1, A 2137.4-2143.2, B 2253.0-2260.6, C 2263.6-2266.8, D 2315.2-2319.6, E 2387.0-2390.2, F 2397.3-2401.0, '
           'G 2405.9-2413.4, H 2435.4-2440.4, I 2508.9-2516.0, J 2543.6-2548.6, K 2550.4-2557.1) '
           'of windah-live19/stream-2308-0002.mp4 (h5) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h5 42:32, the reunion hug); the final choice SWIM FOR IT / NO SURRENDER (35:38-35:42); the jump off the bridge (37:33-37:40); "
         "Lucia in the water (37:44); the mugshot (38:35); 'Jason di penjara bener' (39:47); 'Tommy punya orang tua ... dengan uang 2 juta' over baby Tommy (39:58-40:12); "
         "TWO YEARS LATER (40:36); 'It's done' and -$2,500,000, 'minus 2,5 juta' (41:49-41:55); Jason walks out free to Lucia and Tommy, 'keluarga cemara' (42:24-42:36). "
         "Word timings from faster-whisper medium. CUT: every credits card with real names (38:18-38:35, 38:52-38:58, 39:08-39:18, 39:38-39:44, 39:54-39:57, 40:16-40:20, "
         "40:32-40:35, 41:42-41:45, 41:58-42:03, 42:18-42:23), the armed police line and the arrest (37:41-38:10), the prison brawl (39:50-39:53), "
         "'anjir' 37:16 and 42:37.5. The game's own ending song plays under 40:40-42:36 (check for music claims). The game subtitle bar sits below the gameplay crop.")
what = "In the final episode Windah replays the last choice, picks SWIM FOR IT and gets the good ending: Jason does two years in prison and walks out to Lucia and Tommy"
