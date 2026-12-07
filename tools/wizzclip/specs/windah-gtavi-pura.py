# Windah GTA VI stream #19 (yt qE2hvqUhBkM, 3 Dec 2026, "EPISODE TERAKHIR"): part 2 of the bad ending. Jason and Lucia are dead, the credits roll,
# and Windah keeps asking chat to pretend it never happened ("ulang aja gak sih ... anggap gak terjadi apa-apa", "gak ada tombol restartnya",
# "kita cut aja, setuju gak?", "Tommy yatim piatu", "pura-pura gak tau ... goodbye live chat"), gets a gold trophy for it ("tropi emas tapi Jason Lucia-nya mati")
# and tells chat "kalian tidak ingat apa-apa?" as the game drops him back in the world with Jason and Lucia alive.
# Facecam-below layout, stream #19 cam (FACES['live19']). Cuts are in FILE seconds of windah-live19/stream-2208-2308.mp4 (h4, file t 0 = 22:08 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): STORY COMPLETE + trophy pop, Windah's hand on his head (h4 43:47).
yt = 'qE2hvqUhBkM'
layout = 'face'; face = 'live19'
tag = 'WINDAH BASUDARA · GTA VI'
base = {'T': (2626.7, 0.0), 'A': (2439.3, 3.4), 'B': (2452.3, 9.15), 'C': (2485.2, 14.65), 'D': (2491.1, 17.85), 'E': (2493.35, 21.3), 'F': (2499.6, 24.95),
        'G': (2594.8, 32.2), 'H': (2625.3, 38.25), 'I': (2648.5, 43.75), 'J': (2665.4, 48.1)}
cuts = [
        ('T', 2627.30, 2629.50),   # 1 h4 43:47: STORY COMPLETE, trophy pop, 'tropi emas tapi Jason Lucia-nya mati' (frame 0, teaser)
        ('A', 2439.90, 2444.45),   # 2 h4 40:40: credits (names blurred), 'eh ulang aja gak sih ... anggap gak terjadi apa-apa guys'
        ('B', 2452.90, 2457.20),   # 3 h4 40:53: TWO YEARS LATER card, the door, '2 tahun kemudian ... siapa tau ada harapan mereka masih hidup, sabar'
        ('C', 2485.80, 2487.80),   # 4 h4 41:26: credits + pause menu (blurred), 'sumpah gak ada tombol restartnya'
        ('D', 2491.70, 2493.95),   # 5 h4 41:32: credits (blurred), 'gak usah ulang, udah terlanjur kecewa'
        ('E', 2493.95, 2496.40),   # 6 h4 41:34: the SOLD house, 'eh gak, di-cut aja gak sih ... setuju gak ... goodbye live chat-nya'
        ('F', 2500.20, 2506.25),   # 7 h4 41:40: the epilogue family photo, 'pura-pura ini aja gak sih? kita cut aja ... setuju gak? ... Tommy yatim piatu' (ends before a viewer name)
        ('G', 2595.40, 2600.25),   # 8 h4 43:15: Cal at his laptop, 'eh pura-pura gak tau, sumpah ... goodbye live chat, pura-pura gak tau ya'
        ('H', 2625.90, 2630.20),   # 9 h4 43:46: STORY COMPLETE card, hand on head, 'tropi emas, tropi emas, tapi Jason Lucia-nya mati'
        ('I', 2649.10, 2652.25),   # 10 h4 44:09: Leonida art card, 'oke, kalian tidak ingat apa-apa? let's go' (after 'anjir' 44:07)
        ('J', 2666.00, 2670.40),   # 11 h4 44:26: back in the world, Lucia 'Hey', Jason and Lucia hug: alive again
        ]
hours = {k: 4 for k in base}
hook = ('JASON LUCIA MATI', 'PURA-PURA GAK TAU AJA')
_subs = [
 ('A', 2440.02, 2442.45, 'ULANG AJA GAK SIH?'),
 ('A', 2442.50, 2444.40, 'ANGGAP <GAK TERJADI APA-APA>'),
 ('B', 2453.12, 2454.84, '2 TAHUN KEMUDIAN'),
 ('B', 2455.16, 2457.15, 'SIAPA TAU <MASIH HIDUP>'),
 ('C', 2486.00, 2487.75, 'GAK ADA <TOMBOL RESTART>'),
 ('D', 2491.78, 2493.20, 'UDAH TERLANJUR <KECEWA>'),
 ('E', 2493.95, 2495.40, '<CUT> AJA, SETUJU GAK?'),
 ('E', 2495.52, 2496.35, 'GOODBYE LIVE CHAT'),
 ('F', 2500.26, 2501.20, '<PURA-PURA> AJA GAK SIH?'),
 ('F', 2501.28, 2504.90, 'KITA <CUT> AJA, SETUJU GAK?'),
 ('F', 2505.38, 2506.25, 'TOMMY <YATIM PIATU>'),
 ('G', 2595.48, 2597.80, '<PURA-PURA> GAK TAU'),
 ('G', 2597.90, 2599.05, 'GOODBYE LIVE CHAT'),
 ('G', 2599.12, 2600.20, 'PURA-PURA GAK TAU YA'),
 ('H', 2627.42, 2628.10, '<TROFI EMAS>'),
 ('H', 2628.14, 2630.15, 'TAPI JASON LUCIA-NYA <MATI>'),
 ('I', 2649.10, 2650.75, 'KALIAN <TIDAK INGAT> APA-APA?'),
 ('I', 2650.84, 2652.20, "LET'S GO!")]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('A', 2439.90, 2444.45, 'ENDING: JASON & LUCIA MATI'), ('J', 2666.80, 2670.40, 'JASON & LUCIA HIDUP LAGI')]
blurs = {2: (1504, 846, 0, 0, 0.0), 4: (1504, 846, 0, 0, 0.0), 5: (1504, 846, 0, 0, 0.0)}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-pura/source.mp4 (also Drive clip-src/windah-gtavi-pura.mp4): '
           '11 pieces (T 2626.7-2630.1, A 2439.3-2445.05, B 2452.3-2457.8, C 2485.2-2488.4, D 2491.1-2494.55, E 2493.35-2497.0, F 2499.6-2506.85, '
           'G 2594.8-2600.85, H 2625.3-2630.8, I 2648.5-2652.85, J 2665.4-2671.0) of windah-live19/stream-2208-2308.mp4 (h4) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h4 43:47, STORY COMPLETE and the trophy pop); over the credits 'ulang aja gak sih ... anggap gak terjadi apa-apa' (40:40-40:44); "
         "TWO YEARS LATER, 'siapa tau ada harapan mereka masih hidup' (40:53-40:57); 'gak ada tombol restartnya', 'udah terlanjur kecewa ... cut aja, setuju gak ... goodbye live chat' (41:26-41:36); "
         "'pura-pura ini aja ... kita cut aja ... Tommy yatim piatu' over the epilogue family photo (41:40-41:46); 'pura-pura gak tau ... goodbye live chat' over Cal (43:15-43:20); "
         "'tropi emas tapi Jason Lucia-nya mati' (43:46-43:50); 'kalian tidak ingat apa-apa? let's go' (44:09-44:12); Jason and Lucia alive and hugging (44:26-44:30). "
         "Word timings from faster-whisper medium (the scan transcript runs ~3 s early here). Credits with real names blurred (whole gameplay panel) in cuts A, C, D. "
         "CUT: the concert/beach (40:09-40:36), the 'Rockstar Games' card (43:00-43:06), Cal's 'No. Fucking. Way.' (43:38), 'anjir' (44:07), the art card with Jason's pistol (43:54), "
         "a viewer name after 'Tommy yatim piatu' (41:46). Game subtitles sit below the gameplay crop.")
what = "After the bad ending kills Jason and Lucia, Windah begs chat to pretend it never happened and the game hands him a gold trophy for it"
