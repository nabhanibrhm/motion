# Part 2/3 of the "putus / bad ending" arc from Windah's GTA VI stream #16 (yt 1WWDTsOVT1g, 30 Nov 2026): Lucia calls Jason ("ini nggak putus!") and he doesn't pick up;
# Windah's voice is hoarse "gara-gara debat mulu sama bocil bad ending"; Lucia's texts to Jason show "masih peduli, cuy".
# Facecam-below layout, stream #16 cam (FACES['live16']). Cuts are in FILE seconds of windah-live16/stream-2032-2132.mp4 (h2, file t 0 = 20:32:46 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): 'apa sih bocil bad ending' (h2 32:14).
# Lucia wears a sports bra and shorts in A2/A3/B: blurred (blurs keyed by 1-based cut number).
yt = '1WWDTsOVT1g'
layout = 'face'; face = 'live16'
tag = 'WINDAH BASUDARA · GTA VI · PART 2 DARI 3'
base = {'T': (1933.6, 0.0), 'A': (576.7, 2.8), 'B': (885.9, 23.2), 'C': (1925.0, 33.7)}
cuts = [
        ('T', 1934.20, 1935.80),   # 0 h2 32:14: 'apa sih bocil bad ending' over the texts (frame 0, teaser)
        ('A', 577.30, 581.60),     # 1 h2 9:37: Lucia's phone, 'telepon ya, telepon ya ... teleponnya, telepon!'
        ('A', 589.90, 592.40),     # 2 h2 9:50: Jason dialing, 'nggak, nggak, ini nggak putus, percaya banget gue nggak putus'
        ('A', 594.85, 596.45),     # 3 h2 9:55: voicemail, 'aduh nggak mau ngangkat dia guys'
        ('B', 886.50, 895.80),     # 4 h2 14:47: 'bang kenapa suaranya serak? gara-gara debat mulu sama bocil bad ending ... kemarin live 8 jam'
        ('C', 1925.60, 1935.85),   # 5 h2 32:06: Lucia's texts to Jason, 'kita masih curhat ... masih peduli cuy ... apa sih bocil bad ending'
        ]
hours = {'T': 2, 'A': 2, 'B': 2, 'C': 2}
hook = ('BOCIL BILANG BAD ENDING', 'WINDAH: GAK PUTUS!')
_subs = [
 ('A', 577.32, 579.85, 'TELEPON YA, TELEPON'),
 ('A', 580.46, 581.55, '<TELEPONNYA>, TELEPON!'),
 ('A', 589.98, 590.75, 'NGGAK, INI <NGGAK PUTUS>'),
 ('A', 590.80, 591.68, 'PERCAYA BANGET GUE'),
 ('A', 591.72, 592.35, '<NGGAK PUTUS>!'),
 ('A', 594.92, 596.00, 'ADUH, <NGGAK MAU NGANGKAT>'),
 ('A', 596.04, 596.40, 'DIA, GUYS'),
 ('B', 886.60, 888.15, 'KENAPA SUARANYA <SERAK>?'),
 ('B', 888.20, 888.88, 'GARA-GARA DEBAT MULU'),
 ('B', 888.90, 889.75, 'SAMA <BOCIL BAD ENDING>'),
 ('B', 889.78, 890.30, 'CAPER BANGET'),
 ('B', 890.32, 891.50, 'BIKIN <SAKIT SUARA> GUE'),
 ('B', 892.24, 893.52, 'KEMARIN LIVE <8 JAM>'),
 ('B', 893.56, 894.98, 'LIVE LAGI, DEBAT LAGI'),
 ('B', 895.04, 895.75, 'SAMA <BOCIL BAD ENDING>'),
 ('C', 1925.64, 1926.65, 'OH, INI KITA NGE-SMS'),
 ('C', 1926.70, 1928.60, 'KITA MASIH <CURHAT>'),
 ('C', 1928.64, 1930.80, 'MASIH CERITA KE JASON'),
 ('C', 1930.84, 1932.00, '<MASIH PEDULI>, CUY'),
 ('C', 1932.94, 1933.90, 'MASIH PEDULI, GUYS'),
 ('C', 1934.20, 1935.80, 'APA SIH <BOCIL BAD ENDING>')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('A', 577.30, 580.00, 'LUCIA TELEPON JASON')]
# (w, h, x, y, start) in source px per 1-based cut number (3 = A2, 4 = A3, 5 = B): Lucia (sports bra) in the alley and the hallway (plus Andy and the studio behind the door)
blurs = {3: (360, 600, 660, 380, 0), 4: (340, 540, 690, 360, 0), 5: (900, 780, 540, 300, 0)}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-putusarc2/source.mp4 (also Drive clip-src/windah-gtavi-putusarc2.mp4): '
           '4 pieces (T 1933.6-1936.4, A 576.7-597.1, B 885.9-896.4, C 1925.0-1936.5) of windah-live16/stream-2032-2132.mp4 (h2) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h2 32:14, 'apa sih bocil bad ending'); Lucia calls Jason, 'ini nggak putus ... nggak mau ngangkat dia' (9:37-9:56); the hoarse voice from arguing with 'bocil bad ending' (14:47-14:56); Lucia's texts to Jason, 'masih peduli, cuy' (32:06-32:16). Word timings from faster-whisper medium. "
         "CUT: the pause-menu chat window with usernames (18:53-19:03). Lucia's sports bra blurred in the alley and hallway pieces; no swears or guns in the kept pieces.")
what = "Lucia calls Jason and he doesn't pick up, Windah's voice is hoarse from arguing with chat, and Lucia's texts show she still cares"
