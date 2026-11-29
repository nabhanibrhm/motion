# Windah GTA VI stream #14 (yt QZQAyvjYiJc, 28 Nov 2026, "MEMECAHKAN MISTERI PALING HOROR"): every ghost mystery of the night in one clip, stream order:
# lighthouse ghost (h3), ghost ship (h3), the creature on the windshield with Jason (tail), the ghost in Lucia's passenger seat (tail), then "ini GTA bukan game horor".
# Facecam-below layout, stream #14 cam (FACES['live14']). Cuts are in FILE seconds: h3 = windah-live14/stream-2233-2333.mp4 (file t 0 = 22:33 WIB), tail = windah-live14/stream-2333-0022.mp4 (file t 0 = 23:33 WIB, refetched from the VOD).
# Source = the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser: the green ghost ship in the binoculars (h3 46:46).
yt = 'QZQAyvjYiJc'
layout = 'face'; face = 'live14'
# base[key] = (file second where the piece starts, its local second in source.mp4)
base = {'T': (2704.0, 0.0), 'L1': (1752.3, 2.7), 'L2': (1778.7, 5.3), 'L3': (1817.3, 14.6), 'S1': (2803.9, 18.5), 'S2': (2827.9, 26.2),
        'W': (1660.7, 33.4), 'W3': (1676.0, 44.9), 'C1': (2698.0, 49.0), 'C2': (2746.3, 59.9)}
cuts = [
        ('S1', 2806.00, 2807.50),   # h3 46:46: the green ghost ship in the binoculars (frame 0, teaser; piece T, the car ghost, is unused: its face sits below the game crop)
        ('L1', 1752.90, 1754.30),   # h3 29:12.9: 'guys, hantu, guys!' (lighthouse stairs)
        ('L2', 1779.30, 1787.40),   # h3 29:39.3: the green ghost grabs Jason at the lamp (game: 'get your hands off me', 'Godfrey')
        ('L3', 1817.90, 1820.60),   # h3 30:17.9: 'gua udah ketemu hantunya, dan kemudian apa?'
        ('S1', 2804.50, 2811.00),   # h3 46:44.5: the ghost ship in the binoculars, 'KAPAL HANTU ITU!'
        ('S2', 2828.50, 2834.50),   # h3 47:08.5: hands on head, 'gue orang pertama yang lihat kapal hantu walau cuma 5 detik' (ends before 'Anjir' 47:21)
        ('W',  1661.30, 1664.90),   # tail 27:41.3: the creature climbs onto the windshield (after Jason's 'oh shit' 27:39.5-27:41)
        ('W',  1668.10, 1671.60),   # tail 27:48.1: still on the windshield (skips Jason's game line 27:45-27:48)
        ('W3', 1676.60, 1679.50),   # tail 27:56.6: 'wah, bener ada hantu guys, bener di atas'
        ('C1', 2698.50, 2708.30),   # tail 44:58.5: Lucia gets into the car, the ghost is in the passenger seat (ends before Lucia's game line at 45:08.5)
        ('C2', 2746.90, 2753.90),   # tail 45:46.9: 'sumpah itu paling serem guys! ini GTA lho! ini GTA bukan game horror!' (after 'anjir' 45:46.4)
        ]
hours = {'T': 3, 'L1': 2, 'L2': 2, 'L3': 2, 'S1': 2, 'S2': 2, 'W': 3, 'W3': 3, 'C1': 3, 'C2': 3}
hook = ('INI GTA 6', 'BUKAN GAME HOROR')
_subs = [
 ('L1', 1752.95, 1754.25, 'GUYS, <HANTU>, GUYS!'),
 ('L3', 1818.00, 1819.40, 'UDAH KETEMU <HANTUNYA>'),
 ('L3', 1819.42, 1820.55, 'TERUS <APA?>'),
 ('S1', 2808.86, 2810.95, '<KAPAL HANTU> ITU!'),
 ('S2', 2830.46, 2832.30, 'GUE ORANG <PERTAMA>'),
 ('S2', 2832.32, 2834.45, 'YANG LIAT <KAPAL HANTU>'),
 ('W3', 1676.68, 1678.70, 'WAH, BENER ADA <HANTU>'),
 ('W3', 1678.72, 1679.45, 'BENER, <DI ATAS>!'),
 ('C2', 2746.92, 2747.85, 'SUMPAH, <PALING SEREM>'),
 ('C2', 2747.88, 2749.90, 'INI <GTA> LHO, GUYS!'),
 ('C2', 2750.44, 2751.60, 'INI GTA LHO!'),
 ('C2', 2751.86, 2753.85, 'INI GTA, <BUKAN GAME HOROR>!')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('L1', 1752.95, 1754.25, 'MISTERI 1: MERCUSUAR'), ('L2', 1779.35, 1781.80, 'MISTERI 1: MERCUSUAR'),
          ('S1', 2804.55, 2807.50, 'MISTERI 2: KAPAL HANTU'),
          ('W', 1661.35, 1664.85, 'MISTERI 3: HANTU JALANAN'),
          ('C1', 2698.55, 2702.00, 'MISTERI 4: PAKAI LUCIA')]
blurs = {}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-hantu/source.mp4 (also Drive clip-src/windah-gtavi-hantu.mp4): '
           '10 pieces of windah-live14/stream-2233-2333.mp4 (h3) and stream-2333-0022.mp4 (tail) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h3 46:46, the ghost ship); lighthouse: 'guys, hantu, guys!', the green ghost grabbing Jason, 'udah ketemu hantunya, terus apa?' (h3 29:13-30:20); the ghost ship in the binoculars and 'gue orang pertama yang liat kapal hantu' (h3 46:44-47:14); the creature on Jason's windshield, 'bener ada hantu' (tail 27:41-27:59); Lucia gets in and the ghost is beside her, then 'ini GTA bukan game horror' (tail 44:58-45:54). Word timings from faster-whisper medium. "
         "CUT: Jason's game lines 'oh shit' (tail 27:39.5) and 'holy f*** shit' (27:45-27:48), Lucia's 'nice f***ing prank' (44:44) and 'what the fu-' (45:08.5+), Windah's 'anjir' (45:11, 45:13, 45:38, 45:46) and the 'clip ... shit' line (h3 47:24). Burned-in game subtitles sit below the face-layout game crop. The game title he names in the recap is not used. Horror creatures only, no guns, gore or revealing outfits in frame.")
what = "Every ghost mystery of Windah's GTA 6 night in one clip: lighthouse ghost, ghost ship, the windshield creature, the ghost in Lucia's car - 'ini GTA bukan game horror!'"
