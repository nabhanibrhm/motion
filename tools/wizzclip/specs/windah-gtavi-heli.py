# Windah GTA VI stream #18 (yt mQ7Hd8780zU, 2 Dec 2026): a sunset helicopter jump. The white helicopter over the clouds, Jason jumps from the open door,
# free-falls over the causeway, opens the canopy, splashes down beside the speedboat ('gue nyebur ... kameranya selamat gak?') and rides off into the sunset ('gila, seru bet').
# Facecam-below layout, stream #18 cam (FACES['live18']). Cuts are in FILE seconds of windah-live18/stream-2305-0004.mp4 (h3, file t 0 = 23:05 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): the canopy opening over the sea at sunset (h3 30:06).
yt = 'mQ7Hd8780zU'
layout = 'face'; face = 'live18'
tag = 'WINDAH BASUDARA · GTA VI'
base = {'T': (1805.4, 0.0), 'A': (1774.8, 3.2), 'B': (1780.4, 7.0), 'C': (1802.4, 22.2), 'D': (1815.9, 33.4), 'E': (1829.3, 41.6), 'F': (1835.8, 47.4)}
cuts = [
        ('T', 1806.00, 1808.00),   # 1 h3 30:06: the canopy opens over the sea and the causeway at sunset (frame 0, teaser)
        ('A', 1775.40, 1778.00),   # 2 h3 29:35: the white helicopter over the sunset clouds, the pilot 'Good luck!' (after the game line at 29:34)
        ('B', 1781.00, 1795.00),   # 3 h3 29:41: Jason in the open door, the jump, free fall through the clouds
        ('C', 1803.00, 1813.00),   # 4 h3 30:03: free fall over the causeway, the canopy opens, drifting down (ends before the other-game line at 30:15)
        ('D', 1816.50, 1823.50),   # 5 h3 30:16: the red smoke marker, splashdown beside the speedboat, climbing aboard
        ('E', 1829.90, 1834.50),   # 6 h3 30:30: 'gue nyebur, gue nyebur, kameranya selamat gak itu? let's go, let's go' (after 30:28-30:30; before the other-game line 30:34.7)
        ('F', 1836.40, 1838.60),   # 7 h3 30:36: the boat into the sunset, 'gila, seru bet' (ends before the military-base line)
        ]
hours = {k: 3 for k in base}
hook = ('LONCAT DARI HELI', 'NYEBUR DEKAT KAPAL')
_subs = [
 ('E', 1830.00, 1831.15, 'GUE <NYEBUR>, GUE NYEBUR'),
 ('E', 1831.22, 1832.90, 'KAMERANYA <SELAMAT> GAK ITU?'),
 ('E', 1833.30, 1834.45, "LET'S GO, LET'S GO!"),
 ('F', 1836.56, 1838.55, 'GILA, <SERU BET>!')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('B', 1786.00, 1789.50, 'LONCAT DARI HELI'), ('C', 1806.00, 1810.00, 'PARASUT DIBUKA'), ('D', 1820.50, 1823.50, 'NYEBUR, LANGSUNG NAIK KAPAL')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-heli/source.mp4 (also Drive clip-src/windah-gtavi-heli.mp4): '
           '7 pieces (T 1805.4-1808.6, A 1774.8-1778.6, B 1780.4-1795.6, C 1802.4-1813.6, D 1815.9-1824.1, E 1829.3-1835.1, F 1835.8-1839.2) '
           'of windah-live18/stream-2305-0004.mp4 (h3) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h3 30:06, the canopy over the sea); the helicopter over the sunset clouds (29:35-29:38); the jump and free fall (29:41-29:55); "
         "the canopy and the drift down (30:03-30:13); the splashdown by the speedboat (30:16-30:23); 'gue nyebur ... kameranya selamat gak itu? let's go' (30:30-30:34); 'gila, seru bet' (30:36-30:38). "
         "Word timings from faster-whisper medium. CUT: the game line at 29:34, Windah naming other games (30:15, 30:34.7), Lucia on the boat (30:28-30:30), the military-base raid after 30:39; "
         "the game subtitle bar (30:24-30:29 swear) sits below the gameplay crop.")
what = "Windah jumps from a helicopter at sunset, free-falls over the sea, opens the parachute and splashes down right beside the speedboat"
