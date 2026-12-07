# Windah GTA VI stream #19 (yt qE2hvqUhBkM, 3 Dec 2026, the final episode "EPISODE TERAKHIR PLEASE DOAKAN GOOD ENDING"): part 1 of the ending pair.
# He saved 2 juta and filled the love meter for the good ending, picks NO SURRENDER at the final roadblock, and still gets the bad ending:
# Jason and Lucia are gone, Tommy grows up without them, and Windah sits with both hands on his head ("gue udah 2 juta, hatinya udah lengkap").
# Part 2 = windah-gtavi-pura (h4 40:37+). Facecam-below layout, stream #19 cam (FACES['live19']). Cuts are in FILE seconds of
# windah-live19/stream-2208-2308.mp4 (h4, file t 0 = 22:08 WIB); the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each).
# Frame 0 = teaser (cut T): the epilogue, a woman lifting little Tommy in the garden while Windah holds his head (h4 39:24).
yt = 'qE2hvqUhBkM'
layout = 'face'; face = 'live19'
tag = 'WINDAH BASUDARA · GTA VI'
base = {'T': (2363.4, 0), 'A': (2071.7, 3.2), 'B': (2186.9, 10.82), 'C': (2222.4, 17.42), 'D': (2287.9, 22.92), 'E': (2302.4, 28.12), 'G': (2357.4, 36.72), 'I': (2408.3, 47.92), 'J': (2415.2, 52.42)}
cuts = [
        ('T', 2364.00, 2366.00),   # 1 h4 39:24: epilogue, Tommy with the woman in the garden, Windah both hands on his head (frame 0, teaser)
        ('A', 2072.30, 2078.72),   # 2 h4 34:32: Key Lento, 'Guys, good or bad ending?' ... 'Kel, I miss you so much, Kel' (ends before Lucia's 'what the f-' 34:38.8)
        ('B', 2187.50, 2192.90),   # 3 h4 36:27: the frozen black-and-white choice SWIM FOR IT / NO SURRENDER, Windah: 'No. Never surrender. You and me, I love you so much, Lou. We never surrender'
        ('C', 2223.00, 2227.30),   # 4 h4 37:03: the convertible rolls at the roadblock under the helicopter (ends before the shooting at 37:08)
        ('D', 2288.50, 2292.50),   # 5 h4 38:08: Windah both hands on his head; the screen (bloodied car) is fully blurred
        ('E', 2303.00, 2310.40),   # 6 h4 38:23: aerial of the car and the police, 'Guys, gue udah 2 juta, gue udah, hatinya udah lengkap, hatinya memba-' (credit names blurred)
        ('G', 2358.00, 2368.00),   # 7 h4 39:18: little Tommy with the volleyball, 'No, Tommy!', the woman picks him up, Windah's hands on his head
        ('I', 2408.90, 2412.20),   # 8 h4 40:09: concert stage, 'Swim ... emang iya swim, swim' (blurred from the shot change 40:11.4)
        ('J', 2415.80, 2419.40),   # 9 h4 40:16: 'Gua kecewa sama lu bang, astagfirullah ... gua mana tau' (screen fully blurred: concert dancers)
        ]
hours = {k: 4 for k in base}
hook = ('UDAH 2 JUTA, HATI PENUH', 'TETEP BAD ENDING')
_subs = [
 ('A', 2072.40, 2074.30, 'GUYS, <GOOD> OR <BAD ENDING>?'),
 ('A', 2077.20, 2078.72, 'KEL, I MISS YOU SO MUCH'),
 ('B', 2188.50, 2190.30, 'NO. <NEVER SURRENDER>'),
 ('B', 2190.36, 2192.10, 'I LOVE YOU SO MUCH, LOU'),
 ('B', 2192.20, 2192.90, '<NEVER SURRENDER>'),
 ('E', 2304.70, 2306.60, 'GUYS, GUE UDAH <2 JUTA>'),
 ('E', 2306.70, 2309.40, 'HATINYA UDAH <LENGKAP>'),
 ('E', 2309.60, 2310.40, 'HATINYA MEMBA...'),
 ('G', 2360.00, 2361.40, 'NO, <TOMMY>!'),
 ('I', 2409.10, 2412.20, 'EMANG IYA <SWIM>, SWIM'),
 ('J', 2415.90, 2417.40, 'GUA <KECEWA> SAMA LU, BANG'),
 ('J', 2417.45, 2419.40, 'GUA MANA TAU...')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('T', 2364.00, 2366.00, 'ENDING GTA 6'), ('B', 2187.50, 2188.40, 'PILIHAN TERAKHIR'), ('C', 2223.00, 2227.30, 'DIA PILIH NO SURRENDER'),
          ('D', 2288.50, 2292.50, 'BAD ENDING'), ('G', 2362.00, 2368.00, 'TOMMY TANPA JASON & LUCIA')]
blurs = {5: (1504, 846, 0, 0, 0.0), 6: (680, 240, 640, 420, 0.0), 8: (1504, 846, 0, 0, 2.5), 9: (1504, 846, 0, 0, 0.0)}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-badending/source.mp4 (also Drive clip-src/windah-gtavi-badending.mp4): '
           '9 pieces (T 2363.4-2366.6, A 2071.7-2079.32, B 2186.9-2193.5, C 2222.4-2227.9, D 2287.9-2293.1, E 2302.4-2311.0, G 2357.4-2368.6, I 2408.3-2412.8, J 2415.2-2420.0) '
           'of windah-live19/stream-2208-2308.mp4 (h4) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h4 39:24, the epilogue with Tommy and Windah's hands on his head); 'good or bad ending? ... Kel, I miss you' (34:32-34:38); "
         "the frozen choice SWIM FOR IT / NO SURRENDER and Windah's 'never surrender ... I love you so much, Lou' (36:27-36:33); the roadblock (37:03-37:07); "
         "Windah's hands on his head over a fully blurred screen (38:08-38:12); 'gue udah 2 juta, hatinya udah lengkap' over the aerial (38:23-38:30); "
         "Tommy and 'No, Tommy!' (39:18-39:28); 'swim, swim' and 'gua kecewa sama lu bang ... gua mana tau' (40:09-40:19). Word timings from faster-whisper medium. "
         "CUT: the shooting and the bloodied car (37:08-38:22, only cut D's blurred cam shot), Lucia's 'what the f-' (34:39), 'anjing' (37:27), the bare-shoulder door shot (38:46), "
         "the beer bottle (39:42-39:48), 'cuk' (39:47, 40:19.5); credit names blurred (E) or off screen; the game subtitle bar sits below the gameplay crop.")
what = "Windah saved 2 juta and maxed the love meter for the good ending in the final episode, picked No Surrender and still got the bad ending"
