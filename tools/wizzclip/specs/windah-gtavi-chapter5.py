# Windah GTA VI stream #18 (yt mQ7Hd8780zU, 2 Dec 2026, titled "APAKAH JASON LUCIA PUTUS"): the answer to the title. Windah doubts the "bad ending"
# (Raul dead, money frozen), Jason and Lucia locked in a guest room ("Are we gonna be okay?" ... "You and me"), they fall asleep together and the
# gold CHAPTER V card lands while Windah grabs his head; it ends on the frozen bank account ("udah ngumpulin 1,5 juta").
# Facecam-below layout, stream #18 cam (FACES['live18']). Cuts are in FILE seconds of windah-live18/stream-2305-0004.mp4 (h3, file t 0 = 23:05 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): CHAPTER V + Windah's hands on his head (h3 18:16).
yt = 'mQ7Hd8780zU'
layout = 'face'; face = 'live18'
tag = 'WINDAH BASUDARA · GTA VI'
base = {'T': (1095.9, 0.0), 'A': (314.7, 3.2), 'B': (1054.2, 11.1), 'C': (1071.9, 18.4), 'D': (1082.2, 26.1), 'E': (1090.9, 30.5), 'F': (1182.9, 43.2)}
cuts = [
        ('T', 1096.50, 1098.50),   # 1 h3 18:16: CHAPTER V, Windah both hands on his head (frame 0, teaser)
        ('A', 315.30, 322.00),     # 2 h3 5:15: elevator, 'gue gak percaya bad ending ... Raul mati, duit kita dibekukan, apakah bisa?' (before 'Hacai' 5:22)
        ('B', 1054.80, 1060.90),   # 3 h3 17:34: guest room, Lucia 'Are we gonna be okay?' / Jason 'Of course we are' (after Giorgio's swearing 17:20-17:30)
        ('C', 1072.50, 1079.00),   # 4 h3 17:52: on the bed, fully clothed, 'You and me' (skips Giorgio's Italian lines 17:40-17:52)
        ('D', 1082.80, 1086.00),   # 5 h3 18:02: 'Let's try and get some sleep' / 'Okay'
        ('E', 1091.50, 1103.00),   # 6 h3 18:11: fade, CHAPTER V, Windah grabs his head, TOP OF THE WORLD MA (ends before Giorgio's wake-up 18:26)
        ('F', 1183.50, 1191.20),   # 7 h3 19:43: phone, ACCOUNT FROZEN, 'tapi sumpah liat, duit gue masih dibekukan ... udah ngumpulin 1,5 juta'
        ]
hours = {k: 3 for k in base}
hook = ('KATANYA MAU PUTUS?', 'MALAH CHAPTER 5')
_subs = [
 ('A', 315.42, 316.60, 'GUE GAK PERCAYA <BAD ENDING>'),
 ('A', 316.68, 317.15, 'DARI TADI BOCIL'),
 ('A', 317.18, 318.60, '<BAD ENDING> MENYERANG'),
 ('A', 318.70, 320.00, 'OH IYA, <RAUL MATI>'),
 ('A', 320.24, 321.35, 'DUIT KITA <DIBEKUKAN>'),
 ('A', 321.42, 322.00, 'APAKAH BISA?'),
 ('F', 1183.78, 1185.90, 'TAPI SUMPAH, LIAT'),
 ('F', 1186.04, 1187.10, 'DUIT GUE MASIH <DIBEKUKAN>'),
 ('F', 1187.18, 1188.40, 'PADAHAL UDAH NGUMPULIN'),
 ('F', 1188.44, 1191.15, '<1,5 JUTA>, GUYS!')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('B', 1055.60, 1058.20, 'LUCIA: KITA BAKAL BAIK-BAIK AJA?'), ('B', 1058.80, 1060.90, 'JASON: TENTU AJA'),
          ('C', 1074.40, 1079.00, 'KAMU DAN AKU'), ('D', 1083.20, 1086.00, 'TIDUR DULU, YUK'), ('E', 1093.80, 1099.00, 'GAK JADI PUTUS!')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-chapter5/source.mp4 (also Drive clip-src/windah-gtavi-chapter5.mp4): '
           '7 pieces (T 1095.9-1099.1, A 314.7-322.6, B 1054.2-1061.5, C 1071.9-1079.6, D 1082.2-1086.6, E 1090.9-1103.6, F 1182.9-1191.8) '
           'of windah-live18/stream-2305-0004.mp4 (h3) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h3 18:16, CHAPTER V and Windah's hands on his head); the elevator doubt, 'gue gak percaya bad ending ... Raul mati, duit kita dibekukan' (5:15-5:22); "
         "the guest room and the bed, 'Are we gonna be okay?' ... 'You and me' ... 'get some sleep' (17:34-18:06); the CHAPTER V card and TOP OF THE WORLD MA (18:11-18:23); the frozen account, "
         "'duit gue masih dibekukan ... udah ngumpulin 1,5 juta' (19:43-19:51). Word timings from faster-whisper medium. "
         "CUT: Giorgio's swearing (17:20-17:30), his Italian lines (17:40-17:52), the wake-up (18:26), Lucia's cropped-hoodie shots (19:05-19:35); the game subtitle bar sits below the gameplay crop.")
what = "The stream asked whether Jason and Lucia break up; instead they fall asleep together and the game drops CHAPTER V on Windah"
