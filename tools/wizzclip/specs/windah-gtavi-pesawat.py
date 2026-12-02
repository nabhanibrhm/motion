# Windah GTA VI stream #17 (yt R8qAK6u_o9Y, 1 Dec 2026), airport heist finale: Lucia flies the hijacked airliner and puts it down in the bay
# ("Alright! I'm going for the water!"); Windah: "apa-apaan, guys? ... itu masuk akal, bisa landing di air gitu ... epic mission, skill player, masterpiece!".
# Facecam-below layout, stream #17 cam (FACES['live17']). Cuts are in FILE seconds of windah-live17/stream-0049-0149.mp4 (h5, file t 0 = 00:49:37 WIB);
# the source is the pieces joined in output order (windah_src.py, ~0.6 s padding each). Frame 0 = teaser (cut T): the airliner hitting the water (h5 51:29).
yt = 'R8qAK6u_o9Y'
layout = 'face'; face = 'live17'
tag = 'WINDAH BASUDARA · GTA VI'
base = {'T': (3088.8, 0.0), 'A': (3060.5, 2.8), 'B': (3068.6, 7.9), 'C': (3076.7, 14.9), 'D': (3096.3, 30.4), 'E': (3117.0, 35.3), 'F': (3123.8, 39.5)}
cuts = [
        ('T', 3089.65, 3091.25),   # 1 h5 51:29: the airliner splashes down in front of the skyline (frame 0, teaser)
        ('A', 3061.10, 3065.00),   # 2 h5 51:01: cockpit, "Yeah, yeah, I got it!" / "Pull it up!" (after "the fucking building" at 51:00.5)
        ('B', 3069.20, 3075.00),   # 3 h5 51:09: "Alright! I'm going for the water!" / "Hold onto something!" / "I'm holding!"
        ('C', 3077.30, 3091.50),   # 4 h5 51:17: "Alright, here we go!", Windah "apa-apaan, guys?", the splash (ends before "holy shit... fuck" at ~51:32)
        ('D', 3096.90, 3100.60),   # 5 h5 51:37: on the boats, "itu masuk akal, bisa landing di air gitu? ada korban, serius?" (game subtitle swear blurred)
        ('E', 3117.60, 3120.60),   # 6 h5 51:58: rescuers pull people out of the water, "epic mission, skill player, masterpiece!"
        ('F', 3124.40, 3126.20),   # 7 h5 52:04: Lucia by the plane's nose, "we did it, boys!" (ends before a real pilot's name at 52:06)
        ]
hours = {'T': 5, 'A': 5, 'B': 5, 'C': 5, 'D': 5, 'E': 5, 'F': 5}
hook = ('PESAWAT DIBAJAK', 'MENDARAT DI LAUT')
_subs = [
 ('C', 3084.40, 3085.70, '<APA-APAAN>, GUYS?'),
 ('D', 3096.95, 3098.00, 'ITU MASUK AKAL?'),
 ('D', 3098.05, 3099.30, 'BISA <LANDING DI AIR>'),
 ('D', 3099.35, 3100.55, 'ADA KORBAN, SERIUS?'),
 ('E', 3117.95, 3119.25, '<EPIC MISSION>'),
 ('E', 3119.30, 3120.55, 'SKILL PLAYER, <MASTERPIECE>!'),
 ('F', 3124.55, 3126.15, 'WE DID IT, BOYS!')]
subs = [(k, s, e, x.replace('<', P).replace('>', V)) for k, s, e, x in _subs]
labels = [('A', 3061.10, 3065.00, 'LUCIA PILOTIN PESAWAT'), ('B', 3069.20, 3075.00, 'MAU MENDARAT DI AIR')]
# (w, h, x, y, start) in source px per 1-based cut number: 5 = the game subtitle "Holy shit... fuck. You good?" (on screen until ~51:38); 7 = Lucia's wet tank top
blurs = {5: (720, 120, 600, 875, 0), 7: (560, 820, 740, 260, 0)}
freeze = 0; endcap = None
srcdesc = ('Source = .cache/wizzclip/windah-gtavi-pesawat/source.mp4 (also Drive clip-src/windah-gtavi-pesawat.mp4): '
           '7 pieces (T 3088.8-3091.6, A 3060.5-3065.6, B 3068.6-3075.6, C 3076.7-3092.2, D 3096.3-3101.2, E 3117.0-3121.2, F 3123.8-3126.3) of windah-live17/stream-0049-0149.mp4 (h5) in output order, 1080p30 re-encoded and joined.')
beats = ("Beats in stream order: frame-0 teaser (h5 51:29, the splash); the cockpit, 'I got it ... pull it up ... I'm going for the water ... here we go' (51:01-51:31), Windah 'apa-apaan, guys?' (51:24), the splash; "
         "on the boats, 'itu masuk akal, bisa landing di air gitu? ada korban, serius?' (51:37-51:41); the rescue, 'epic mission, skill player, masterpiece' (51:58-52:00); 'we did it, boys' (52:04). Word timings from faster-whisper medium (id and en). "
         "CUT: the cabin fight and gunfight before 50:44, game swears 'holy shit' (50:53), 'the fucking building' (51:00.5), 'holy shit... fuck' (51:32-51:36, subtitle blurred in cut 5), the real pilot's name (52:06), 'ah, shit' (52:16). Lucia's wet tank top blurred in cut 7.")
what = "Lucia puts the hijacked airliner down in the bay, and Windah calls it an epic mission and a masterpiece"
