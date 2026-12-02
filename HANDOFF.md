# Handoff: production status (2 Dec 2026)

Commit only when requested. Before changes, read `ai-routing.md` and route by the current shared-module responsibilities there.

## Claude: start here

**The shared application is implemented, all seven original episodes are migrated, and episodes 08 (`ump`), 09 (`sadap`) and 10 (`ksp`) were produced on it end to end. Continue from it; do not repeat the migration or copy an old episode project.** The branch is `hyperframes` (refactor committed as `1f67202`, later work on top), pushed to `origin/hyperframes` up to this handoff. Preserve existing modified and untracked work.

**2 Dec 2026 (Windows): KASUS #19 `krljadwal` (episode 33) voiced and rendered; stream #17 recorded and scanned; Wizz Clip pesawat + parasut built; putus Part 1/2 posted.**

- **33 `krljadwal` (KASUS #19) "Jadwal Baru KRL: Keretamu Makin Lama?"**: Gapeka 2026 on KRL Jabodetabek from Tue 1 Dec. Blue Line peak headway ~15 → ~17 min (KAI Commuter: all long-distance trains must stop at Bekasi), crowding at Sudirman / Tanah Abang / Duri, KAI apology + promised evaluation, trips 1,065 → 1,079. New **reaksi** scene: three commuter quotes, unnamed, by line only (Kompas ×2, Liputan6). Animated side-view KRL trains in every scene (a local `train()` SVG helper copied into each scene file): train pulling in on the hook, a two-train headway diagram whose gap stretches 15 → 17, a packed 8-car train in reaksi, dense vs sparse train streams after "Padahal", a train over the departure board on the cover. Sources S1-S7 and "Jangan dipakai" (160→122 trips, Green Line fault, feeder trips, Nambo: single-outlet or conflicting) in `script-short.md`; no Kemenhub/DPR reaction found as of 2 Des ~17:00. First voice take 63.5 s, so hook/reaksi/vonis were shortened and re-voiced (~380 credits). Master `out/33-krljadwal-short.mp4` (Windows only): 60.0 s, -14.0 LUFS, -0.9 dBTP; caption `out/caption/33-krljadwal-caption.txt` (589 chars). **Not posted.** Follow-up the same day KAI announces the evaluation result / a revised timetable, or the DPR/Kemenhub respond.
- **Stream #17** (`R8qAK6u_o9Y`, 1 Dec 20:49:37 to ~01:52 WIB): 5 hour files + a 143 s tail in `windah-live17/` and Drive `GTA6/live17-2026-12-01/`; live chat dropped at 22:30, so the full replay was refetched (`chat/R8qAK6u_o9Y.live_chat.json`). `ideas-live17.md` on Drive (10-row picks table; putus thread pays off: h1★1 → h4★1 → h5★1 could be a 3-part arc). `FACES['live17']` = (1552, 532, 368, 276), 36 px higher than #16.
- **Wizz Clip built, not posted** (specs/recipes in git, sources on Drive `clip-src/`): `windah-gtavi-pesawat.mp4` (38.0 s, h5: Lucia lands the hijacked airliner in the bay; swear subtitle and Lucia's wet top blurred) and `windah-gtavi-parasut.mp4` (43.3 s, h2: storm seaplane, grass landing, selfie, parachute onto the roof, then Windah's "klip ya, bikin epic moment"; platform-name line and campaign chant cut).
- **Posted:** putus arc Part 1 and Part 2 (moved to `out/wizzclip/uploaded/`, Drive sources deleted). Part 3 still to post (≥2 h after Part 2). Local mp4s of streams #10-#14 deleted (scans kept).

**1 Dec 2026 (Windows): stream #16 recorded and scanned; idea list on Drive; 5 Wizz Clip clips built (modif, iq from stream #15; the 3-part "putus" arc from stream #16).**

- **Stream #16** (`1WWDTsOVT1g`, "JASON DAN LUCIA TOLONG JANGAN PUTUS BAD ENDING....", live 19:32:46 to ~01:12 WIB, ~5 h 39 min): `windah-live16/stream-1932-2032` through `-2332-0032` (3600 s each), then the last batch failed and the tail refetch got `stream-0032-0113.mp4` (39:20) from the VOD. All on Drive `GTA6/live16-2026-11-30/` and scanned. Chat covers the whole stream (84.9K messages).
  - `ideas-live16.md` (Drive): 5 hours + the last 40 min, ★ 2 per part, a 12-row picks table. Running thread "putus / bad ending" (chat says Jason and Lucia broke up, Windah keeps saying "gak putus"). Off-limits: h2 25:19–27:00 (perfume self-promo), h2 58:14–58:30 (betting app), h2 22:19–23:19 (catfight + platform name).
- **`windah_recipe.py`:** `FACES['live15']` and `FACES['live16']` = (1552, 568, 368, 276); the stream #15 cam sits lower than #14, and #16 uses the same spot.
- **Clips built, not posted** (`out/wizzclip/`, captions next to them, sources on Drive `GTA6/clip-src/`, specs/recipes in git):
  - `windah-gtavi-modif.mp4` (43.4 s, stream #15 h1): the family SUV modded with "yang paling mahal" everything, then crashed seconds after leaving the shop. Teaser = the flipped car next to the gold SUV.
  - `windah-gtavi-iq.mp4` (47.0 s, stream #15 h1): "ada solusi dari segala hal … IQ dan ketenangan", then he drives off a bridge into the river. Teaser = the police car in the river.
  - **"Putus" arc, 3 parts (user picked h1 ★1, h2 ★2, h5 ★2; post in order, ≥2 h apart):**
    - `windah-gtavi-putusarc1.mp4` (45.4 s, h1): "berdoa supaya nggak putus", Lucia's short texts ("ciri-ciri orang selingkuh?"), the silent treatment at home, "tetep true ending".
    - `windah-gtavi-putusarc2.mp4` (33.6 s, h2): Lucia calls and Jason doesn't pick up, Windah hoarse from "debat sama bocil bad ending", her texts ("masih peduli, cuy"). Lucia's sports bra is blurred in the alley and hallway (blur keys are **1-based cut numbers**). The pause-menu piece (18:53) was dropped because chat usernames show.
    - `windah-gtavi-putusarc3.mp4` (37.5 s, h5): "Raul yang suruh jaga jarak, bukan putus", "so sweet", then the two in bed ("aman, ini gak putus"). Teaser and ending use the bed shots (dark, under a blanket); an exterior shot runs h5 ~33:53–33:57, so cuts avoid it. Cut: "idiot" (1:57), "ngajak tidur" (26:51), the swear at 27:06.
- **Still open:** posted clips to move to `uploaded/` once reported (modif, iq, putusarc1–3, kolam, hantu, silva, wibu, maafortu, stylist, Cerita P1); Ulta Levenia (police statement check or HotWizz episode, user hasn't answered); stream #12 hour 5 a/b/c; Cerita P2/P3 held.

**30 Nov 2026 (Windows): streams #14 and #15 recorded and scanned; idea lists on Drive; 2 Wizz Clip clips built (kolam, hantu); HotWizz #14 `silva` (episode 32) built.**

- **Stream #14** (`QZQAyvjYiJc`, "RUPANYA GTA ADALAH GAME HOROR", live 20:33 to ~00:22 WIB): `windah-live14/stream-2033-2133`, `-2133-2233`, `-2233-2333` and the tail `-2333-0022` (2843 s), all on Drive `GTA6/live14-2026-11-28/` and scanned. `ideas-live14.md` is on Drive.
  - **Tail refetch bug:** the first VOD refetch came back with video only up to 8:36 (516 s) while the audio and the container duration were full length, so the old check passed. `run.sh` now checks the video stream (`ffprobe -select_streams v:0 -show_entries stream=duration`). Copy `windah-live14/run.sh` or later for the next stream.
- **Stream #15** (`FqsOxDalo6U`, "APA YANG TERJADI TERHADAP JASON DAN LUCIA DI CHAPTER 4", live 19:55 to ~01:06 WIB, 5 h 11 min):
  - The scheduled ID `fbGXQ4O6Z8Q` went live for 24 s at 19:42 and was deleted; the recorder treated it as the end. Windah restarted on a new ID, so the runner was re-pointed (old run moved to `windah-live15/old-fbGXQ4O6Z8Q/`; the useless `stream-1942-1944.mp4` is still on Drive). **When a stream "ends" within minutes, check the channel's `/streams` list for a new ID.**
  - Hours `stream-1955-2055`, `-2055-2155`, `-2155-2255` (3600 s each), then the last batch failed on a network error (getaddrinfo) at 23:47 while the stream was still live. The tail refetch fetched 10800 s to the VOD end, so `stream-2255-2347.mp4` really runs 2 h 11 min (22:55 to ~01:06). The first refetch try was short (4101 s video) and the new video-duration check retried it. All on Drive `GTA6/live15-2026-11-29/` and scanned. Chat capture stopped at ~23:43 WIB.
  - `ideas-live15.md` (Drive): 5 parts (hour 4 and the last 66 min both use local times of the 2 h 11 min file), ★ 2 per part, a picks table. Suggested: a Jason/Lucia "drifting apart" arc (h3 47:07, h4 17:24, tail 2:00:24), or singles h1 SUV mod "langsung nabrak", h2 crop-duster landing, tail "duit receh 4 ribu". The user hasn't picked. Hour 3 0:00–32:09 breaks the ToC (shootout).
  - Idea sections were written by one subagent per part from the scan (transcript, sheets, peaks, chat); verify on footage before cutting.
- **Clips built, not posted** (`out/wizzclip/`, captions next to them, sources on Drive `GTA6/clip-src/`, specs/recipes in git):
  - `windah-gtavi-kolam.mp4` (39.2 s, stream #13 h2 ~38:20–41:10): Jason jumps off a rooftop into a pool and gets WASTED (it's Jason, not Lucia). Captions kept ≤22 chars (wider ones overflow); "Minecraft" is only spoken, never captioned.
  - `windah-gtavi-hantu.mp4` (57.0 s incl. 4 s outro, over the 50 s guideline because it is a compilation): stream #14's four ghost mysteries in stream order (lighthouse, ghost ship, windshield creature, ghost in Lucia's car) with a ghost-ship teaser at frame 0 (the car ghost's face sits below the game crop). Cut: game English swears (timed from the subtitle strip at fps 2; English whisper timing is unreliable), Windah's "anjir"s, the "clip… shit" line, the real horror-game title.
- `windah_recipe.py`: `FACES['live13']` and `FACES['live14']` = (1568, 516, 352, 264).
- **HotWizz #14 `silva` (episode 32), "4 Siswi SMA Jadi Tersangka":** Malang student death, four 16-17-year-old suspects, UU SPPA identity rule (no names, faces or addresses of the children) and half-sentence angle. Rendered to `out/32-silva-short.mp4`, caption `out/caption/32-silva-caption.txt`. Added `khofifah.jpg` (public-domain official portrait) to `assets/shared/people/`.
- **Still open:** posted clips to move to `uploaded/` once reported (kolam, hantu, silva, plus wibu, maafortu, stylist, Cerita P1); stream #12 hour 5 a/b/c; Cerita P2/P3 held; picks from `ideas-live13/14/15.md`.

**28 Nov 2026 (Windows): stream #13 recorded and scanned (hours 1-5); idea list saved on Drive. No clips built yet.**

- **Stream #13** (`Qi_ySF2S3ms`, "MISI PALING EPIC MERAMPOK BANK TERBESAR"; it was scheduled for 19:15 but went live at 19:47 and ran to 01:28 WIB):
  - Recorded by the detached runner `.cache/wizzclip/windah-live13/run.sh`.
  - Hours `stream-1947-2047` through `-2347-0047` (3600 s each) are on Drive `GTA6/live13-2026-11-27/` and scanned.
  - The last 41 min (`stream-0047-0128`) failed post_live again, as on #11/#12.
- **New: automatic tail refetch.** `run.sh` now does the gap.sh step itself:
  - If the final batch FAILED, it polls every 10 min for `was_live`, then fetches `*A-<duration>` from the VOD and copies it to Drive.
  - The scan loop stops once every done batch is scanned.
  - It is still a per-stream copy in `.cache`, not folded into `tools/wizzclip/live_hourly.sh`. Copy `windah-live13/run.sh` for the next stream and change the ID, the folder and the Drive dir.
  - At 02:05 the VOD was still `post_live`, so check `windah-live13/hourly.log` for the tail.
- **New rule (user, 28 Nov):** idea lists are saved as `.md` in the stream's Drive folder (`G:\My Drive\GTA6\liveN-YYYY-MM-DD\ideas-liveN.md`). Write them straight away once all hours are scanned.
- **`ideas-live13.md`:**
  - Covers hours 1-5, with 7 headings per hour, ★ top 2 per hour and a picks table.
  - Suggested: a two-part Nicole heist arc (h4 34:28 replay decision → h5 47:40 perfect cable, still "She's gone").
  - Clean singles: h3 16:10 Lucia salon makeover, h2 37:57 pool jump wasted.
  - The tail section is still to add.
  - The user hasn't picked yet.
  - Contact sheets are 1 frame/20 s, so verify footage before cutting.
- **Still open from #12:** the hour 5 choice (a/b/c), and moving posted clips to `uploaded/` once the user reports them.

**27 Nov 2026 (Windows): stream #12 fully recorded and scanned; 3 Wizz Clip clips built from it; Cerita GTA 6 Part 1 flopped.**

- **Stream #12** (`WnVFoAGVftc`), live 19:04–00:00 WIB: `windah-live12/stream-1904-2004`, `-2004-2104`, `-2104-2204`, `-2204-2304` (3600 s each) and `-2304-0000` (3292 s), all on Drive `GTA6/live12-2026-11-26/` and scanned (transcript, sheets, chat spikes). The last live batch failed 3 times right after the stream ended (post_live) and was refetched from the VOD by `windah-live12/gap.sh` (waits for `was_live`, which came at 01:29, ~1.5 h after the end). The broken video-only partial was deleted (user OK). `windah_recipe.py` gained `FACES['live12']` (same crop as live11).
- **Clips built, not posted** (`out/wizzclip/`, captions next to them, sources on Drive `GTA6/clip-src/`, specs/recipes in git):
  - `windah-gtavi-wibu.mp4` (30.8 s, h1 19:09–19:57): Yago secretly wraps Jason's freshly painted white car in an anime livery, "Yago wibu, kocak!". Cut: both "mampus", the hood close-up (the hood girl shows cleavage), and the mod-shop shot (the facecam moves into the mod-shop menu, so the face panel showed HUD).
  - `windah-gtavi-maafortu.mp4` (34.4 s, h4): a parent in chat complains about the adult scenes; Windah pauses and apologizes to parents ("gamenya 18+"). The film shoot is fully blurred, the chat window (usernames) blurred, the spoken username cut. Borderline for the ToC because of the 18+ theme; the user decides.
  - `windah-gtavi-stylist.mp4` (35.9 s, h3): Windah styles Lucia's casual outfit, chat calls it "jamet". Cut: two "anjir", the shorts/legs close-ups. Some store previews show tube/crop tops (mid shots): flagged to the user.
- **Hour 5 pick pending:** the user's "crocodile" pick was my misreading; the spike is Lucia holding Halifax at gunpoint (shoot or spare), after a dark adult scene. Offered: (a) NSFW ToC-breaking clip with the adult scene blurred, (b) only "percaya dia atau enggak? gua udah capek dibohongin" (chat: JANGAN PERCAYA, the stream's biggest spike, h5 34:10–34:31) ending before the gun, (c) skip.
- **Idea lists** for all 5 hours were given in chat (hour 1 → wibu; hours 2–5 → the user picked the three above).
- **Cerita GTA 6 Part 1** (posted 26 Nov 18:46): 23 views / 7.2 s avg / 0% full at 1 h 40 min, 42 views at ~3 h. Parts 2 and 3 held; narrated story explainers lose to Windah stream clips on this account.
- **faster-whisper on Windows:** passing a file path fails (`av.open()` got `metadata_errors`, PyAV version mismatch); feed a float32 numpy array from ffmpeg s16le instead. For Windah's own words under loud game audio, transcribe the scan's `boost.wav`, not the stream file.

**26 Nov 2026 (Windows): Wizz Clip "Cerita GTA 6" 3-part story series rendered; makeover arc built; stream #12 recording; disk cleanup.**

- **"Cerita GTA 6" (storyline explained, full story + ending, the user's choice), news template, Nisa voice (~2,020 Cartesia credits, user OK).** Not posted. Post parts 1 → 2 → 3, at least 2 h apart (part 3 = ending spoiler).

  | File (`out/wizzclip/`) | Length | Frame 0 |
  |---|---|---|
  | `news-gta6story1.mp4` | 51.4 s | JASON & LUCIA PUNYA ANAK? (baby Tomás, prologue → locker trap → hard drive) |
  | `news-gta6story2.mp4` | 49.0 s | MENTOR MEREKA DIKHIANATI (motel → Raul → bank vault → plane in the bay → Valentina → Giorgio) |
  | `news-gta6story3.mp4` | 55.0 s | SPOILER ENDING (Giorgio's betrayal → Méndez → tower → bridge: jump / no surrender / best ending) |

  - All -14.0 LUFS, narration only (source audio never used). Captions `out/wizzclip/news-gta6story{1,2,3}-caption.txt` (439–467 chars, 5 hashtags, footage + plot credits).
  - Specs `tools/wizzclip/news/gta6story{1,2,3}/news.json`, voice committed in each `voice/`. Plot research (2+ sources per line; mid-tier outlets GTABase, Gfinity, Fextralife, Overdrive, FandomWire; big outlets unreachable) in `tools/wizzclip/news/gta6story1/research.md`. Single-source details were left out; no dollar thresholds.
  - Footage (not in git): 1080p video-only sections in `.cache/wizzclip/gta6story/src/<videoid>-<start>.mp4` from Perfect Score's no-commentary chapter walkthroughs (Ch1 `ubomimJd6eY`, Ch2 `PONwxNK7Hss`, Ch3 `Su4Th6NDrLA`, Ch4 `qYBCLhD0eH0`), Ben-Gun True Ending `CXsSTUHr8ww`, MELOO final mission `wXaYuJRQjsg`, plus Rockstar trailer 1. Fetch script `.cache/wizzclip/gta6story/hd.sh`. None of these creators states clipping permission: credit is shown, but a claim is possible.
  - Burned-in cutscene subtitles (one had "coño") are hidden with the new `video.zoom` / `video.focusY` options (zoom 1.22, focusY 0.15). Gore avoided (FoxPlay's bloody bad ending not used; Raul's beating shown in shadow; Jason bleeding on the boat in part 1).
  - Check by ear: "gara-gara", "Tasnya", "motel" (part 1), "teluk" (part 2). Part 3 is 55 s (over the 50 s arc rule; kept to fit the ending).
- **News template (`tools/wizzclip/news/render.mjs`):** `kind` may now be `CERITA`; `video.zoom` (1..2) + `video.focusY` (0..1) scale past full height and crop vertically (new cache key `v4`; zoom 1 keeps the old keys).
- **Makeover arc (stream #11), built, not posted:** `out/wizzclip/windah-gtavi-makeoverarc1.mp4` (45.0 s) and `-arc2.mp4` (52.5 s), -14.0 LUFS, captions next to them; specs/recipes `windah-gtavi-makeoverarc{1,2}`; sources on Drive `GTA6/clip-src/`. Cut: "polo", a TV lawyer's name, a film-title line, swears. Part 2 blurs the chat/poll window (usernames). `windah_recipe.py` gained `FACES['live11']` (same crop as live10). Windows renders of recipe clips take ~40 s each now.
- **Stream #12** (`WnVFoAGVftc`, "GTA VI MENUJU 100% STORY ATAU MISTERI", scheduled 26 Nov 19:00 WIB): detached runner `.cache/wizzclip/windah-live12/run.sh` (recorder + scan loop) → Drive `GTA6/live12-2026-11-26`.
- **Disk cleanup (user's OK; D: 13 → 62 GB free):** local stream recordings of #2–#9 deleted after a byte-size match with Drive (scan folders and chat kept); `.cache/wizzclip` folders of posted clips and their superseded versions, `gta6story/scout`, old news builds, `.cache/build`, `.cache/stills`, `%TEMP%\motion-stills` deleted. Streams #10/#11 and unposted clip folders kept.

**25–26 Nov 2026: KASUS #18 `cpns` (episode 31) voiced and rendered; stream #11 recorded; yt-dlp bumped.**

- **`cpns`:** "CPNS 2026 Dibuka Jumat: Kamu Bisa Daftar?", researched and built the day Panselnas announced the selection (25 Nov). `out/31-cpns-short.mp4`, 59.0 s, -14.0 LUFS; caption `out/caption/31-cpns-caption.txt` (515 chars).
  - Hook (the user's wording): "Kamu nunggu lama CPNS? Mulai Jumat ini kamu bisa daftar, dan tujuh puluh ribu kursinya ada di kehutanan."
  - Facts: registration opens Fri 27 Nov via SSCASN; 154.052 formasi; kehutanan 70.000 (60.000 polisi kehutanan, SMA/SMK–S1); age 18-35; closing date not announced. Sources and a "jangan dipakai" list (167.133, closing date, NIP 1 Juni 2027, unverified minister quote) are in `episodes/31_cpns/script-short.md`.
  - The first voice ran 70.4 s; four lines were trimmed and re-voiced (Cartesia).
  - Not posted yet. Post by Friday morning while searches peak. Follow up the same day the closing date or the full formasi list is published.
- **Stream #11** (`5m-Xi8lgvWY`, "GTA VI MENUJU 100%"): 19:26:04 to 00:11 WIB, fully recorded and scanned in `.cache/wizzclip/windah-live11/` and on Drive `live11-2026-11-25`: stream-1926-2026, -2026-2126, -2126-2226, -2226-2326 (3600 s each) and stream-2326-0011 (2634 s; VOD 17034 s). Chat in `.cache/wizzclip/chat/5m-Xi8lgvWY.live_chat.json`. No idea list or clips yet.
  - Hours 1 and 2 failed live: yt-dlp 2026.10.26 fails the n challenge for player b485e332 ("No video formats found"). The recorder was restarted (`run2.sh`) with 2026.11.23 from an isolated `.cache/wizzclip/ytdlp-2026.11.23` via `PYTHONPATH` and refetched both. The last piece failed right after the stream ended (post_live) and was refetched from the VOD by `windah-live11/gap.sh`.
- **yt-dlp bumped to 2026.11.23** in `requirements-lock.txt` (the user's OK) and installed in the Windows `.venv`; the `PYTHONPATH` workaround is no longer needed. On WSL run `.venv/bin/pip install yt-dlp==2026.11.23`. Web/DASH formats still need `--cookies-from-browser firefox` (without cookies only m3u8 comes back).

**25 Nov 2026 (WSL): the 7 stream #9/#10 clips rendered and on G:; old unposted clips deleted here.**

| Clip | Length | Loudness | Caption |
|---|---|---|---|
| `windah-gtavi-lompat.mp4` | 26.9 s | -13.9 LUFS | 374 chars |
| `windah-gtavi-ventilasi.mp4` | 19.4 s | -14.0 LUFS | 385 chars |
| `windah-gtavi-rajaiblis.mp4` (NSFW) | 20.3 s | -14.0 LUFS | 372 chars |
| `windah-gtavi-portalarc1.mp4` | 46.7 s | -14.0 LUFS | 372 chars |
| `windah-gtavi-portalarc2.mp4` | 35.3 s | -13.4 LUFS | 335 chars |
| `windah-gtavi-email-masuk.mp4` | 24.6 s | -14.0 LUFS | 299 chars |
| `windah-gtavi-portalan.mp4` (NSFW) | 36.2 s | -14.0 LUFS | 423 chars |

- All 7 masters were copied to `G:\Other computers\My Laptop\out\wizzclip\` (none existed there before), and the captions (5 hashtags each) were fetched into `out/wizzclip/`.
- Contact sheets look right: NSFW tags on rajaiblis and portalan, and the rajaiblis first-cut blur is in place. In portalan cut 3 (about 5 s), something small in the man's hand may be the pistol edge, so check it at full size before posting.
- The ear and eye checks listed in the entry below are still to do.
- With the user's OK, the 26 older unposted masters and their captions (ufo, ufoarc, chase, mandy, mending-balap, misteriarc and others) were deleted from `out/wizzclip/` on this laptop, matching the Windows cleanup on 24 Nov. The `.cache/wizzclip/<slug>/` build folders and the misteriarc local backup are kept.

**24 Nov 2026 ~16:30 (WSL): misteriarc1/2 rendered and on G:.**

| Clip | Length | Loudness | Caption |
|---|---|---|---|
| `windah-gtavi-misteriarc1.mp4` | 39.6 s | -14.0 LUFS | 367 chars |
| `windah-gtavi-misteriarc2.mp4` | 30.3 s | -13.8 LUFS | 319 chars |

- Captions were fetched from G:; each has only the 5 campaign hashtags. Frames checked: teaser at frame 0, live8 face crop, blurs, PART tags, outro.
- **An earlier short version existed on this laptop.** Untracked specs and recipes from about 07:55 today used opaque cards over the full frame, with no outro or watermark, at about 15 s and 7 s. They blocked the pull, so they were moved, not deleted:
  - specs, recipes and the build script: `.cache/wizzclip/misteriarc-local-backup-20261124/`
  - renders and captions: `out/wizzclip/windah-gtavi-misteriarc{1,2}-local.mp4` and `-local-caption.txt`
  - sources: `.cache/wizzclip/windah-gtavi-misteriarc{1,2}/source-local-1627.mp4`
- Its 07:51 masters were on G: under the final names. With the user's OK, they were replaced by the new renders (14.1 MB and 16.3 MB).
- Still to check by ear before posting: the name joins (P2 ~39:41 and 37:17, P1 29:33) and whether P2's teaser clips "nanas". Post P1, then P2 at least 2 h later.

**25 Nov 2026: streams #9 and #10 recorded, idea-listed, and 7 clips built (not rendered).** The user deleted every unposted clip on 24 Nov (to start clean), so these 7 are the only unposted Wizz Clip builds.

- **Stream #9** (`zYTPbx83wCQ`, ritual satanis), 19:59–21:06 WIB on 24 Nov: `stream-1959-2059` (3600 s) and `stream-2059-2124` (387 s). The stream really ended at ~21:06 (VOD 3989 s), so nothing is missing.
- **Stream #10** (`wJVeWiqMJ-M`, portal masa lalu), 22:08–01:21 WIB: `stream-2208-2308`, `-2308-0008`, `-0008-0108` (3600 s each), `-0108-0122` (771.6 s). Hour 3 and the tail failed live ("No video formats found") and were refetched from the VOD with `.cache/wizzclip/windah-live10/gap.sh`.
- Both are in `.cache/wizzclip/windah-live9/` and `-live10/`, in Drive `live9-2026-11-24` and `live10-2026-11-24`, fully scanned with chat spikes from full chat logs.
- **Idea lists:** `tools/wizzclip/campaigns/motionklip/windah-gtavi-ideas-live9.md` and `-live10.md`.
- **Facecam:** `FACES['live9']` and `['live10']` = `(1568, 516, 352, 264)`, tighter so the shirt's chest logo stays out.
- **NSFW extras:** the user now allows separate clips that break the MotionKlip ToC: raw swears, and nudity/sex/gore only if blurred. They must be labelled as ToC-breaking.

| Clip | Stream | Type | Length | Hook |
|---|---|---|---|---|
| `windah-gtavi-lompat` | #9 | clean | 22.9 s | MISTERI LOMPAT MOTOR / SALTO DI UDARA |
| `windah-gtavi-ventilasi` | #9 | clean (weakest) | 15.4 s | TANPA BANTUAN VIEWER / KATA WINDAH |
| `windah-gtavi-rajaiblis` | #9 | **NSFW** | 16.3 s | GUA JADI RAJA IBLIS / SERIUS |
| `windah-gtavi-portalarc1` | #10 | clean, part 1 | 42.7 s | IT'S BETTER BE WORTH IT / MISTERI TERSULIT DI DUNIA |
| `windah-gtavi-portalarc2` | #10 | clean, part 2 | 31.3 s | PORTAL ITU NYATA / AKHIRNYA TERBUKA |
| `windah-gtavi-email-masuk` | #10 | clean | 20.6 s | BELUM ADA EMAIL GUE NIH / AKHIRNYA MASUK |
| `windah-gtavi-portalan` | #10 | **NSFW**, raw swears | 32.2 s | PORTAL-PORTALAN?! / ...ADA, NYATA |

Sources are in Drive `GTA6/clip-src/`; captions (5 hashtags each) in `out/wizzclip/`. Post the portal arc in order. On the first WSL render, check:
- `rajaiblis`: shotgun blur over the whole first cut; a small demon figure is unblurred in the background; the gore boss shot was cut.
- `portalan`: pistol edges outside the blur in cut 3; no subtitle in the first second.
- `portalarc2`: possible licensed club music in the 3.4 s club cut.
- `portalarc1`: teaser audio and countdown numbers. `lompat`: the "NGGAK BISA 2X" subtitle. `email-masuk`: sign blur.
- All hooks and subtitles are Claude's wording.

**24 Nov 2026: stream #8 arc `misteriarc1`/`misteriarc2` built (not rendered).** The user picked the misteri → rumah-nanas idea. It's a 2-part story in stream order, with the facecam-below layout and `FACES['live8'] = (1480, 516, 440, 330)` (same as live7). Specs and recipes are in git; the sources are in Drive `GTA6/clip-src/<slug>.mp4` and the captions in `out/wizzclip/<slug>-caption.txt`.

| Clip | Length | Hook | Cuts |
|---|---|---|---|
| `windah-gtavi-misteriarc1` | 35.6 s + outro | SATU MISI LAGI, SUMPAH / HABIS ITU MISTERI | teaser p5 37:43.7 (pineapple stop from afar), h4 32:23, 32:36, 34:28, 54:23, p5 29:02-29:51 (vote, count to ten, "gue Google tapi gue gak spoiler") |
| `windah-gtavi-misteriarc2` | 26.2 s + outro | MISTERI SEPANJANG LIVE / CUMA ADA RUMAH NANAS | teaser p5 39:21, then p5 37:16-37:57 (arrival), 39:07-39:44 (search, "cuma halte berbentuk nanas", "cuma rumahnya doang!") |

h4 = `stream-2204-2304.mp4` (WIB = local + 22:04); p5 = `stream-2304-2346.mp4` (+ 23:04).

- **Spoken cartoon names (company IP):** every one is cut out, including one inside the payoff line. Subtitles, hooks and captions say only "rumah nanas".
- **Game crops:** `(656,0,864)` for part 1 and `(700,0,800)` for part 2. They keep Lucia's top, the chat poll window (usernames) and the taskbar out of frame.
- **Blurs:** the "MEET BRIAN & LORI" tooltip in part 1, and the bus-company sign in part 2.
- **Dropped shots:** h4 34:56 for an adult-entertainment sign; h4 54:21-54:23 for a van with "WTF" on its door.

On the first WSL render, check:
- each join around a removed name, listening for a stray name syllable (part 2 about 39:41 and 37:17, part 1 at 29:33)
- whether part 2's teaser clips the end of "nanas"
- the blurs and subtitle placement on rendered frames
- a "LEONIDA INTERCITY BUS SERVICE" plate visible for about 2 s near 39:30 (judged a public service name, not a brand)

**24 Nov 2026: `AGENTS.md` added for Codex.** Codex reads `AGENTS.md`, not `CLAUDE.md`. The new file points Codex to `CLAUDE.md`, `HANDOFF.md` and `ai-routing.md` (its Codex tiers). It also restates the commit, two-laptop, output and privacy rules, and the Wizz Clip/MotionKlip rules, which until now lived only in Claude's private memory: ToC, the 5 hashtags, 2 h posting gap, look, cut order and idea lists. `ai-routing.md` now says that Codex gets its instructions from `AGENTS.md`. Keep `AGENTS.md` in step when those rules change.

**24 Nov 2026: stream #8 recorded, scanned and idea-listed; HotWizz #30 cawapres posted; segel and hulk posted.**

- **Stream #8:** the video ID is `z6sBvvg_004`, with a lowercase z. Tool output can show it as `Z6s…`, and the wrong case makes YouTube say "unavailable".
  - It ran from 19:04 to 23:46 WIB on 23 Nov.
  - Pieces: `stream-1904-2004`, `-2004-2104`, `-2104-2204` and `-2204-2304` (3600 s each), plus `stream-2304-2346` (2484 s). The last piece was refetched from the VOD after the live recorder failed at the end.
  - All five are in `.cache/wizzclip/windah-live8/` and in Drive `G:\My Drive\GTA6\live8-2026-11-23\`. Each has a full scan, including `chat-spikes.md` built from the full chat replay (`.cache/wizzclip/chat/z6sBvvg_004.*`).
- **Stream #8 idea list:** `tools/wizzclip/campaigns/motionklip/windah-gtavi-ideas-live8.md`.
  - It's a weak stream, and there is no ending: it stops on a "satu misteri lagi" cliffhanger.
  - Top picks: misteri → rumah-nanas (a 2-part arc), nitro, vice-city, patung and grafiti.
  - The user hasn't picked any yet. Stream #8 still needs a `FACES['live8']` rect when the first clip is built.
- **`LIVE_URL` override:** `live_hourly.sh` and `chat_capture.sh` now accept an optional `LIVE_URL` env var (for example the channel `/live` URL). Without it they behave as before. It wasn't needed in the end, because the real fault was the ID case.
- **HotWizz #30 `cawapres` (case #13):**
  - Covers Prabowo's letter naming the two vice-president candidates, Amran first, plus public opinion on both names.
  - `out/uploaded/30-cawapres-short.mp4` (57.7 s) is posted.
  - New three-photo cover: `cover.people` with 3 entries, rendered by `coverTrio()` in `hotwizz-kit.js`. It's validated in `hotwizz.mjs` and covered by a test. The other 27 episodes produce identical output.
  - New public-domain photos: `assets/shared/people/amran.jpg` and `sugiono.jpg`.
  - Cartesia reads raw "MPR" correctly, so there's no respelling. `hw-split` headlines don't support `*emphasis*`, and a stamp longer than about 12 characters overflows.
- **Posted Wizz Clips:** segel and hulk were moved to `out/wizzclip/uploaded/`, and their Drive `clip-src` files were deleted.
- **Research:** KASUS/HotWizz topics are in `.cache/research/2026-11-23/hotwizz-kasus.md` (not in git). Top pick: UMP 2027. Others: pemutihan pajak kendaraan (ends 30 Nov) and PPN DTP on Nataru flight tickets.

**23 Nov 2026 ~06:30 (WSL): mending-balap and hulk rendered; Drive stream folders renamed.**

| Clip | Length | Loudness | Caption |
|---|---|---|---|
| `windah-gtavi-mending-balap.mp4` | 26.6 s | -14.0 LUFS | 364 chars |
| `windah-gtavi-hulk.mp4` | 26.7 s | -14.0 LUFS | 363 chars |

- Both masters were copied to `G:\Other computers\My Laptop\out\wizzclip\` (neither existed there before), and the captions were fetched into `out/wizzclip/`. Each caption has only the 5 campaign hashtags.
- The live7 face crop is clean. Hulk frame 0 was checked at full size: the red on the giant's leg reads as dirt, not gore, so the teaser stays.
- Still to do before posting: check the mending-balap dollar amount by ear (20:28, 29:28, 30:09, 30:40).
- **Drive stream folders are now `live[n]-[yyyy-mm-dd]`:** `live1-2026-11-18` (new, holds stream #1's 4 files that were in the `GTA6` root), `live2-2026-11-19`, `live3-2026-11-19`, `live4-2026-11-20`, `live5-2026-11-21`, `live6-2026-11-22`, `live7-2026-11-22`. File names (`stream-HHMM-HHMM.mp4`) and `clip-src` are unchanged. Older entries below that say stream #1 is in the `GTA6` root or use `live5`/`live6`/`live7` without a date are out of date. On Windows, point any recorder or `run.sh` at the new folder names.

**23 Nov 2026: stream #7 idea lists and two clips built (not rendered).** The idea list is `tools/wizzclip/campaigns/motionklip/windah-gtavi-ideas-live7.md`. The "SIAP TAMAT" title has no finale or credits, and most of the stream is NSFW (guns, heists, strip club, the Red Hulk fight).

The user picked two clips. Both use the facecam-below layout with the new face rect `FACES['live7'] = (1480, 516, 440, 330)` in `windah_recipe.py`. Specs and recipes are in git. The sources are in Drive `GTA6/clip-src/<slug>.mp4`, and the captions are in `out/wizzclip/<slug>-caption.txt`.

| Clip | Length | Hook | Source cuts (hour 2, `stream-2259-0001.mp4`, WIB = local + 22:59) |
|---|---|---|---|
| `windah-gtavi-mending-balap` | 22.6 s + outro | RAMPOK CAPEK-CAPEK / MENDING BALAP | teaser 30:40, then 20:26-20:32, 29:25-29:35, 30:05.8-30:10.85, 30:38-30:41.5 |
| `windah-gtavi-hulk` | 22.7 s + outro | RED HULK / BENERAN ADA DI GTA VI | teaser 52:13.5 (giant at the barn, no hit), then 53:03.6-53:19.9, 56:13.9-56:29.7 |

Before posting:
- Check the dollar amount by ear. Medium hears "lima ratus dolar", small heard "50", and the subs say LIMA RATUS. Times: 20:28, 29:28, 30:09, 30:40.
- Eyeball hulk frame 0. The giant has red stains on his leg; if it reads as gore, swap the teaser.

Render on WSL with `python tools/wizzclip/wizzclip.py recipe <slug>`.

**23 Nov 2026 00:08: Windah stream #7 recorded and scanned (no clips yet).** The stream is `MWQtXTTAgeM` ("GTA VI SIAP TAMAT 100%..."). It ran live from 21:59 to about 00:01 WIB and was recorded by `live_hourly.sh` through the detached runner `.cache/wizzclip/windah-live7/run.sh`. There are two full hour files, with no gaps:
- `stream-2159-2259.mp4`, 3600 s
- `stream-2259-0001.mp4`, 3688 s

Both files are in `.cache/wizzclip/windah-live7/` and in Drive `G:\My Drive\GTA6\live7-2026-11-22\`. Each has a `scan-*` folder with a transcript, contact sheets, peaks and `chat-spikes.md`. The chat replay is in `.cache/wizzclip/chat/MWQtXTTAgeM.*`. The idea lists are not written yet; the user will ask for them.

`scan_next.sh` now uses `grep -a`, because yt-dlp progress output made `hourly.log` look binary. Before this fix, scan_next silently missed batches, as happened with stream #6's gap refetch.

**22 Nov 2026 ~03:15 and ~21:50 (WSL): UFO arc and segel rendered.** Sources came from Drive `clip-src`. Each master was copied to `G:\Other computers\My Laptop\out\wizzclip\` (none existed there before), and the Windows captions were fetched into `out/wizzclip/`.

| Clip | Length | Loudness | Caption |
|---|---|---|---|
| `windah-gtavi-ufoarc1` | 51.7 s | -14.0 LUFS | 432 chars |
| `windah-gtavi-ufoarc2` | 44.7 s | -13.8 LUFS | 382 chars |
| `windah-gtavi-ufoarc3` | 46.7 s | -13.6 LUFS | 389 chars |
| `windah-gtavi-ufoarc4` | 52.0 s | -14.0 LUFS | 394 chars |
| `windah-gtavi-segel` | 29.0 s | -14.0 LUFS | 397 chars |

- **ufoarc contact sheets (P1, P4):** the hook, the "PART N DARI 4" tag, the subtitles and the face layout look right.
  - In P1 at 0 s and ~43 s, the game's photo-mode menu ("PHOTO … OFF") shows at the right edge of the facecam box: the `live5` crop catches some game screen. It's minor; to fix it, move the crop left a little.
- **segel:** the `live6` facecam crop is clean, and the outro card is right.
- **Still to do:** check the swear spots by ear before posting (listed in the Windows entries below). The old `ufo1/2/3` are still in `out/wizzclip/` and on G:, unposted and replaced.

**22 Nov 2026 ~18:20-22:00 (Windows): stream #6 recorded and scanned; `windah-gtavi-segel` built. RENDER IT FIRST.**
- **Stream #6** (u_Lb6sh9N0M, 13:15-16:12 WIB, mostly racing):
  - Hour files are in `.cache/wizzclip/windah-live6/` and Drive `G:\My Drive\GTA6\live6-2026-11-22\`.
  - A connection reset cut hour 2 at 37:41. The rest was refetched as `stream-1452-1515.mp4` (VOD 5855 s).
  - Chat: `.cache/wizzclip/chat/u_Lb6sh9N0M.*`; stream-wide spikes in `windah-live6/u_Lb6sh9N0M-spikes.md`.
  - Idea lists for all 3 hours: `tools/wizzclip/campaigns/motionklip/windah-gtavi-ideas-live6.md`.
- **scan_next.sh bug:** it greps hourly.log without `-a`. yt-dlp progress output makes the log look binary, so a batch line appended late is never seen. I scanned the gap file by hand. Fix: use `grep -a` in scan_next.sh.
- **`windah-gtavi-segel`** ("Segelnya Windah kebuka🤣"):
  - **Content:** 25 s main plus outro. Windah's swears during the races, **uncensored**, including "ngentot" (h2 A 25:01) and "memek" (h2 B 6:44).
  - **USER DECISION:** the user explicitly chose raw swears for MotionKlip, knowing it breaks the campaign's no-swear rule and TikTok's rules. This is a one-off; don't apply it to other clips.
  - **Layout:** face, with new `FACES['live6'] = (1520,552,400,300)`. The source is in Drive `clip-src`.
  - **Render:** `python tools/wizzclip/wizzclip.py recipe windah-gtavi-segel`
  - **Caption:** Windows only, `out/wizzclip/windah-gtavi-segel-caption.txt`.
  - **Check by ear:** the start of K4, the end of K3, and the end of K6 (just before an in-game "Ha!").
- **Next race clips:** recommended order `scripted` (h1 win), `kebalik`, a crash montage, then `last`. None are built.

**22 Nov 2026 ~03:00 (Windows): UFO arc rebuilt as 4 parts in stream order (`windah-gtavi-ufoarc1..4`). RENDER THESE FIRST, in order. The old `ufo1/2/3` are superseded: do not post them.**
- **Why:** the user rejected the 3-part version because its cuts jumped out of stream order. The new parts tell the arc chronologically, ≤50 s each. Each opens on a ~1.2 s teaser of that part's most striking shot under the hook, then plays in order.
- **Render on WSL** (sources are in Drive `clip-src` as `windah-gtavi-ufoarc1..4.mp4`; LN values are stored in each recipe):
  ```
  python tools/wizzclip/wizzclip.py recipe windah-gtavi-ufoarc1
  python tools/wizzclip/wizzclip.py recipe windah-gtavi-ufoarc2
  python tools/wizzclip/wizzclip.py recipe windah-gtavi-ufoarc3
  python tools/wizzclip/wizzclip.py recipe windah-gtavi-ufoarc4
  ```
- **The parts** (layout `face`, face `live5`):

  | Part | Main length | Hook | Covers | Frame 0 |
  |---|---|---|---|---|
  | P1 | 47.7 s | UFO DI GTA VI / CHAT NAGIH UFO 3 JAM | chat asks for the UFO → night → forest → beam → a figure lowered in the beam ("ibu-ibu gemoy?") | disc in the beam |
  | P2 | 40.65 s | MIMPI ALIEN / LUCIA MASUK LUBANG HITAM | the woman ("bring me my car") → spam sleeping → sleeping with Jason → portal | portal |
  | P3 | 42.65 s | KODE DARI MIMPI / TERNYATA BUKA PINTU | eggs, Earth, keypad, doors → after waking → tower → code 3241 opens the door | eggs |
  | P4 | 47.95 s | ALIEN BAYI / LUCIA SELAMATIN ANAK ALIEN | control room → radiation room → baby alien → rescue and lift → UFO over the tower → "manusia jahat, alien baik" | UFO over the tower |

- **Hooks have no "/":** Audex has no "/" glyph, so the hooks read "PART N · …" and the tag reads "PART N DARI 4". The captions say "Part N/4".
- **Captions:** Windows only, at `out/wizzclip/windah-gtavi-ufoarc1..4-caption.txt` (382–432 chars, exact 5 hashtags). Fetch them for posting.
- **windah_recipe.py:** two new optional spec fields, `tag` (the credit line) and `labels` (small Paper bridge labels at y450, e.g. "MALAM INI", "SETELAH BANGUN"). Defaults are unchanged.
- **Posting:** P1 → P4 in order, ≥2 h apart.
- **Check by ear before posting** (cuts sit next to swears):
  - P1 h4 27:25.4: "anjir" just before "ke tengah hutan".
  - P1 end h4 28:42: Lucia's "what the f…".
  - P3 h5 ~31:00: "anjeng virus" (the cut ends at 31:04.8).
  - P4 h5 49:32 and 49:49: "what the f…" and "Fuck".
  - All teasers' audio.
  - The P2 in-game lines ("oh Tuhan…") are paraphrased.
- **Drive:** delete the old `windah-gtavi-ufo1/2/3.mp4` sources from Drive `clip-src` only when the user says so.

**21 Nov 2026 ~11:40-23:00 (WSL): kode, chapter2, vs5 and ganteng-face rendered; new `windah-gtavi-dc-face`; classic dc deleted.**
- **Renders** (from Drive `clip-src`, copied to `G:\Other computers\My Laptop\out\wizzclip\`, Windows captions fetched):

  | Clip | Length | Loudness |
  |---|---|---|
  | `kode` | 25.6 s | -14.0 LUFS |
  | `chapter2` | 21.8 s | -13.4 LUFS (slightly hot; TikTok normalises it) |
  | `vs5` | 30.1 s | -14.0 LUFS |
  | `ganteng-face` | 21.8 s | -14.0 LUFS |

- **ganteng-face:** the `live4` face crop (1480,560,440,330) shows a strip of gameplay (chairs, legs) on the left of the cam panel. Try shifting x by about +60-80 px before more `live4` face clips. ganteng-face has no caption of its own; use the ganteng caption.
- **New spec `tools/wizzclip/specs/windah-gtavi-dc-face.py`:**
  - dc in the facecam-below layout (`face = 'live3'`, `srcslug = 'windah-gtavi-dc'`). Generated with `windah_recipe.py windah-gtavi-dc-face <dc LN> 58`, so the hook is 58 px and "STREAM KEMARIN MATI MENDADAK" fits.
  - Output: `out/wizzclip/windah-gtavi-dc-face.mp4`, 32.7 s, -14.0 LUFS, frames checked. It and its caption (a copy of the dc caption) are on G:.
  - The game shows behind Windah in the cam panel because his stream #3 cam is keyed with no box. That's expected.
- **Classic dc dropped by the user:** deleted `out/wizzclip/windah-gtavi-dc.mp4` and its caption on WSL. The G: copy `windah-gtavi-dc.mp4` is still there; delete it on Windows.
- **Moved to `uploaded/` on WSL:** troll and vs5.
- **Still to post:**
  - dc-face
  - bigfoot2
  - kode
  - ganteng or ganteng-face (one of them)
  - chapter2
  - bpjs
  - lagu (pistol blurs)
- **Old unposted versions** still in WSL `out/wizzclip/` (chase, chase-sensor, lucia-jason-clean(-sensor), mandy, mandy-v2): the user hasn't decided whether to delete them.

**22 Nov 2026 ~01:40-02:00 (WSL): UFO 3-part series rendered.**
- **Renders** (from Drive `clip-src`, no recipe changes):

  | Clip | Length | Loudness |
  |---|---|---|
  | `ufo1` | 28.4 s | -13.9 LUFS |
  | `ufo2` | 28.7 s | -14.1 LUFS |
  | `ufo3` | 24.6 s | -13.1 LUFS (loud source, as flagged; left as is) |

  Four frames of each checked.
- **Facecam:** the `live5` rect sometimes shows game HUD labels ("PHOTO", "OFF") beside Windah, because his cam is keyed with no box. It's minor.
- **Files:** masters copied to `G:\Other computers\My Laptop\out\wizzclip\`. Captions fetched from G: into WSL `out/wizzclip/`.
- **Not posted.** Order: ufo1 → ufo2 → ufo3, at least 2 h apart, ahead of the older queue (dc-face, bigfoot2, kode, ganteng/ganteng-face, chapter2, bpjs, lagu).

**22 Nov 2026 ~01:30 (Windows): stream #5 recorded, UFO 3-part series built. Render these first, in order.**
- **Recording:** stream #5 `lF_QYSm2T-Q` ("GTA VI MENUJU 100% KATANYA ADA UFO", 21 Nov 19:16–00:14 WIB) was recorded by `live_hourly.sh` into `.cache/wizzclip/windah-live5/` (Windows). Hours are also on Drive `G:\My Drive\GTA6\live5-2026-11-21\`. Live chat was captured, and every hour was scanned with chat spikes.
- **Ideas:** `tools/wizzclip/campaigns/motionklip/windah-gtavi-ideas-live5.md` holds the hour 1 list, the full UFO/alien arc timeline with ToC times, and short lists for hours 2–5.
  - The UFO and the alien are real gameplay. Lucia's dream (h5 24:45–33:40) gives the clue code 3241, which opens the "Restricted area" door.
- **Facecam:** `windah_recipe.py` gets a `'live5'` face rect (1480,538,440,330). All three parts use `layout='face'`.
- **Render, in order:**
  1. `python tools/wizzclip/wizzclip.py recipe windah-gtavi-ufo1`
     - "AKHIRNYA UFO MUNCUL / SETELAH MISI-MISI DULU", 24.35 s main.
     - Beam, then "misteri UFO di akhiran", then Google says night only, then "ideal buat ketemu misteri UFO", then the disc zoom.
  2. `python tools/wizzclip/wizzclip.py recipe windah-gtavi-ufo2`
     - "KODE DARI MIMPI LUCIA / TERNYATA BUKA PINTU", 24.65 s.
     - The 3241 door with "kode yang di alien di mimpi", then the dream: portal, eggs, Earth.
  3. `python tools/wizzclip/wizzclip.py recipe windah-gtavi-ufo3`
     - "ALIEN KETEMU DI GTA VI / WINDAH: BUKAN AI!", 20.6 s.
     - "Viralin guys, alien nyata di bumi… bukan AI… eh? dia bayi."
- **Sources and captions:** sources are on Drive `clip-src/windah-gtavi-ufo{1,2,3}.mp4`. Captions are in `out/wizzclip/windah-gtavi-ufo{1,2,3}-caption.txt` on Windows ("Part X/3"). After rendering, copy each master and caption to G: as usual.
- **Posting:** post ufo1, then ufo2, then ufo3, at least 2 h apart.
- **Check by ear:**
  - ufo1: the beam shots carry only game audio; the cut ends before the "what the f…" at h4 28:08.
  - ufo2: the "DUNIA FUTURISTIK" caption against the audio, and no "anjir" at the start.
  - ufo3: "viralin" (not "viralkan"), no "anak-anak" tail, and the loud source level.
- **ToC:** cut, not blurred, everywhere: Lucia's bra top and shirtless Jason, swears and swear subtitles, the weapon wheel and rifle, and Windah's "motion clip" line (self-promo).

**21 Nov 2026 15:47 (Windows): posted and stats.** `map-leonida`, `windah-gtavi-troll` and `windah-gtavi-vs5` are posted. They were moved to `out/wizzclip/uploaded/`, and the troll and vs5 Drive sources were deleted.
- **Numbers so far:**
  - map-leonida: 1,528 views, 13.1 s avg watch, 7.08% full watch, 86 likes, 5 saves.
  - vs5 (about 1.7 h old): 674 views, 11.7 s, 1.84%.
  - troll: 527 views, 8.0 s, 2.96%.
  - sepatu2 (2 days old): 466 views, 8.3 s, 3.26%.
- **Lesson:** visual-led clips (map, GTA V vs VI side-by-side) hold about 50% longer than Windah talk clips. Full watch is under 8% for every clip at about 30 s.
- **Next:** make more comparisons, possibly a vs5 part 2 with the plane crash and sunset drive beats. Try talk clips at 15–20 s with the punchline in the first 3 s. In a beat list, put the strongest beat last as well as first.

**21 Nov 2026 (Windows): facecam-below layout; Windah recipe generator moved into the repo.**
- **Generator:** `tools/wizzclip/windah_recipe.py` (spec → recipe json+ass) and `tools/wizzclip/windah_src.py` (source builder) are the former scratchpad `mk_live.py`/`mk_src.py`, with the same output. Specs are in `tools/wizzclip/specs/`. Regenerating reproduces the committed recipes, except chapter2's `.ass`, whose subs were moved to y745 by hand.
- **New `layout = 'face'` (the user's choice for future Windah clips).**
  - Gameplay is cropped tighter (default source crop 1504x846 at 0,0) so the baked-in corner cam falls outside the frame, with no blur. It is scaled to 1080x608 at y364.
  - Windah's facecam is cropped from the source (`face = 'live4'` (1480,560,440,330) or `'live3'` (1480,686,440,330), or an explicit 4:3 tuple) and enlarged to 520x390 in a 4 px Volt frame at x276 y994–1392, clear of TikTok's bottom caption zone (y>1400) and icon column (x>960).
  - Hook sits at y318, tag at y326, subs at y905 over the gameplay. The banner and outro are unchanged.
  - `game = (x,y,w)` overrides the crop for letterboxed cutscenes; `srcslug` reuses another clip's source.
- **Test recipe `windah-gtavi-ganteng-face`** uses ganteng's Drive source; nothing new was uploaded. It could be posted instead of ganteng. Render with `python tools/wizzclip/wizzclip.py recipe windah-gtavi-ganteng-face`.
  - The last sub was wrapped by hand onto two lines in the `.ass`, because "BOCIL JENGGOT MENYERANG GAK?" was clipped. The classic ganteng recipe still has this clipping.
- **Drive clip-src cleanup:** sources of the 10 uploaded clips were deleted, so Drive now holds only the unposted ones. When a clip is posted, delete its source.

**21 Nov 2026 (Windows): GTA V vs GTA VI comparison short `windah-gtavi-vs5`.**
- **Format** follows a TikTok side-by-side reference by TAMRIX. The layout stacks two 1080x520 panels: GTA V on top (YouTube gameplay, muted) and Windah's GTA VI stream with facecam below (his audio only). A beat label sits in the gap, and the hook "GTA VI VS GTA V / BEDANYA GILA BANGET" uses roman numerals because Audex draws 5 as S. Main runs 25.9 s, plus the 4 s outro.
- **Beats:**
  - MAKAN DAN MINUM: vending soda vs Lucia's taco, "realistis banget cuy".
  - AIR DAN OMBAK.
  - MEDITASI DAN YOGA: Michael's yoga (720p upscaled) vs Jason meditating.
  - OLAHRAGA: GTA Online chin-up bar vs Windah's pull-ups, "12 buat cowok sih GG ya".
- **Dropped:** crash (no clean vanilla real-time GTA V clip) and police (GTA V traffic stops only exist in LSPDFR mods). There are no "GTA 5 gak ada" claim cards, because those get debunked in comments.
- **Source:** pre-stacked 1920x2160 on Drive `G:\My Drive\GTA6\clip-src\windah-gtavi-vs5.mp4`. Render with `python tools/wizzclip/wizzclip.py recipe windah-gtavi-vs5`.
- **Caption:** `out/wizzclip/windah-gtavi-vs5-caption.txt` (Windows; credits the GTA V channels, asks "Pilih 5 atau 6?"). Not posted.
- **Check:** the hook sits close to the TikTok top bar.
- **Pending on chat_spikes.py** (Kai Cenat live test, 1 h, worked): compute the p75/median only over the captured span (joining mid-stream makes them 0), and add English stopwords. Live capture only gets "Top chat", about 5.4k messages per hour.

**21 Nov 2026 (Windows): chat capture wired into the stream pipeline.**
- **New `tools/wizzclip/chat_capture.sh VIDEO_ID [START_EPOCH]`.** It runs in the background and always exits 0. It captures live chat with `--no-part`, so the file is readable while it grows, and writes `.cache/wizzclip/chat/<id>.start`. If the stream has ended it downloads the replay instead. If neither exists it logs "no chat replay".
- **Who starts it:** `live_hourly.sh` and `vod_hourly.sh` start it automatically. Opt out with `--no-chat` or `CHAT=0`.
- **Per-hour spike report:** after each hour's scan, `scan_next.sh OUT_DIR [VIDEO_ID]` runs `chat_spikes.py --window A:B --start <id>.start`. The report goes to `OUT/scan-NAME/chat-spikes.md`. Cite "chat spike #N" in the hourly idea list; spikes are hints only, so check the transcript and frames.
- **Two chat formats:** live-captured chat carries `timestampUsec`, not VOD offsets, so a live file needs `--start`. Replay files work as before, and full-VOD mode output is unchanged.
- **Not yet tested on a real live stream.** On the first live run, confirm that the spike times line up with the video to within about 1 s.

**21 Nov 2026 (Windows): chat-spike pass + two new clips (kode, chapter2).**
- **New tool** `tools/wizzclip/chat_spikes.py` (stdlib). Input is a yt-dlp live_chat JSON. It finds spikes in the 10 s chat rate against a ±150 s median baseline and writes `.cache/wizzclip/chat/<id>-spikes.md/.json`, with ROLLCALL tags. Download the chat with `yt-dlp --skip-download --write-subs --sub-langs live_chat`.
  - Stream #3 (`B2Bon2X1jPQ`) has no chat replay.
  - Stream #4 (`03qhcshfeMY`): 168,906 messages, weak spikes (top score 2.34).
- **Verdict on the six clips:**
  - `ganteng` sits on spike #20, the "clip that" moment.
  - `lagu`, `troll` and `bpjs` are away from spikes but fine; nothing changed.
  - `dc` and `bigfoot2` have no chat data.
- **Two new recipes** from spikes that match unbuilt ideas. Sources are on Drive `GTA6/clip-src/`. Captions are in `out/wizzclip/<slug>-caption.txt` (not in git).
  - `windah-gtavi-kode` (idea C1, spike #7, chat spams 4017): safe code, 21.54 s main. Hook "CHAT LEBIH JELI DARI WINDAH / KODE BRANKAS KETEMU WKWK", fs66.
    - "anjing" at 14:33 is cut. The "PLANT EXPLOSIVE / ENTER CODE" prompt is blurred.
    - The HUD pistol icon and ammo count stay visible at top right.
    - The "Ayolah ayolok" chant in the transcript was a whisper hallucination.
  - `windah-gtavi-chapter2` (idea H4, spike #11): "gue orang pertama yang chapter 2… Brando dan Agnes", 17.78 s main. Hook "WINDAH KLAIM ORANG PERTAMA / SAMPAI CHAPTER 2 GTA VI", fs66.
    - "anjay" is cut. Five subs were moved to y745 by hand in the .ass; redo this if the .ass is regenerated.
- **WSL render:**
  ```
  for s in kode chapter2; do mkdir -p .cache/wizzclip/windah-gtavi-$s; cp "/mnt/g/My Drive/GTA6/clip-src/windah-gtavi-$s.mp4" .cache/wizzclip/windah-gtavi-$s/source.mp4; python tools/wizzclip/wizzclip.py recipe windah-gtavi-$s; done
  ```
  Then copy each master and its caption to G: as the existing block describes.
- **Check by ear:** kode's "anjing" join at about 5.9–7.2 s, and the words "kebuka sendiri" and "Laki Mafia". **By eye:** whether kode's HUD pistol icon needs a blur.
- **Not posted yet.**

**21 Nov 2026 ~10:10-10:40 (WSL): the six stream #3/#4 clips rendered.**
- **Renders** (`out/wizzclip/`, from Drive `clip-src`, no recipe changes):

  | Clip | Length | Loudness |
  |---|---|---|
  | `dc` | 32.7 s | -14.0 LUFS |
  | `bigfoot2` | 30.7 s | -14.0 LUFS |
  | `ganteng` | 21.8 s | -14.0 LUFS |
  | `lagu` | 30.5 s | -13.9 LUFS |
  | `troll` | 31.0 s | -14.0 LUFS |
  | `bpjs` | 29.3 s | -14.0 LUFS |

  I checked one frame of each.
- **Files:** masters copied to `G:\Other computers\My Laptop\out\wizzclip\`. Captions copied from G: into WSL `out/wizzclip/`.
- **Not posted yet.** Suggested order: dc first (sequel to sepatu2), then bigfoot2, then the rest. One clip at a time, at least 2 h apart.
- **Open items:**
  - `lagu`'s pistol blur needs the user's OK; otherwise drop its last two cuts.
  - Check the best-guess words in bigfoot2 and bpjs by ear.

**21 Nov 2026 ~09:00-10:30 (Windows): six short recipes from streams #3/#4 built (the user's picks D2, F1, C2, E1, G2, H1). Render them on WSL.**
- **Render:**
  ```
  git pull
  for s in dc bigfoot2 ganteng lagu troll bpjs; do mkdir -p .cache/wizzclip/windah-gtavi-$s; cp "/mnt/g/My Drive/GTA6/clip-src/windah-gtavi-$s.mp4" .cache/wizzclip/windah-gtavi-$s/source.mp4; python tools/wizzclip/wizzclip.py recipe windah-gtavi-$s; done
  ```
- **The six clips:** each was test-rendered here, frames checked, then the test files were deleted. Every recipe's description has the cut map and beats.

  | Recipe | Idea | Main length | Hook (line 1 / line 2) |
  |---|---|---|---|
  | `windah-gtavi-dc` | D2 | 28.65 s | STREAM KEMARIN MATI MENDADAK / KATANYA CUMA DC WKWK |
  | `windah-gtavi-bigfoot2` | F1 | 26.7 s | AKHIRNYA KETEMU BIGFOOT / LANGSUNG PINGSAN WKWK |
  | `windah-gtavi-ganteng` | C2 | 17.75 s | CUMA DI STREAM WINDAH / JASON-NYA GANTENG WKWK |
  | `windah-gtavi-lagu` | E1 | 26.45 s | WINDAH BIKIN LAGU / BUAT JASON DAN LUCIA |
  | `windah-gtavi-troll` | G2 | 27.0 s | STREAMER MANA YANG KUAT? / SATU LAWAN 17 RIBU TROLL |
  | `windah-gtavi-bpjs` | H1 | 25.25 s | AYANG SEKARAT DI RUMAH SAKIT / UNTUNG DITANGGUNG BPJS WKWK |

- **Sequels:** `dc` follows the posted sepatu2 (stream cut off), and `bigfoot2` pays off the posted bigfoot ("tetep gak ketemu").
- **Content checks and blurs:**
  - `ganteng` blurs the cutscene subtitle strip for the whole clip, because one line reads "Patron: Dickheads". I dropped its last line, which played over Donnie with his subtitle swear.
  - `lagu` uses the verse 19:47:13–19:47:25 and skips 19:47:25–19:47:50, where Jason lifts Lucia onto the counter while they make out. The two short stretches where a pistol is handed over or held (2.4 s and 2.6 s) are blurred, except the facecam column. The handoff lesson says to cut weapons rather than blur, but those lines are the song's payoff. If the user objects, drop the last two cuts.
  - `bigfoot2` shows the rifle only slung on Jason's back, and the faint (black frames plus an in-game "Ugh… fuck" subtitle) is cut.
- **Best-guess words** (check by ear):
  - `bigfoot2`: "gue pingsan tadi" (medium only heard "totem ritual").
  - `bpjs`: "kita cuma couple" (whisper heard "kita nyala kapal").
- **Sources:** on Drive `GTA6/clip-src/windah-gtavi-{dc,bigfoot2,ganteng,lagu,troll,bpjs}.mp4`. Each is a set of 1080p30 parts joined in output order.
- **Captions:** `out/wizzclip/windah-gtavi-<s>-caption.txt` on Windows, each with the 5 campaign hashtags. WSL needs to copy them from `G:\Other computers\My Laptop\out\wizzclip\` or take them from this handoff. campaign.json lists the six recipes.
- **Posting:** one clip at a time, at least 2 h apart. Check that the moment isn't already posted by other clippers.

**21 Nov 2026 ~00:00-02:20 (Windows): streams #3 and #4 downloaded and scanned; idea lists written; Leonida map video built.**
- **Streams #3 and #4:**
  - Downloaded in hourly batches with the new `tools/wizzclip/vod_hourly.sh`, which works on finished VODs and logs the same "batch NAME done" lines, so `scan_next.sh` works on it too.
  - #3 is `B2Bon2X1jPQ`: 19 Nov from 22:15, 7333 s. It continues the day-2 stream that cut off.
  - #4 is `03qhcshfeMY`: 20 Nov 18:32–22:24.
  - Files are in `.cache/wizzclip/windah-live3/` and `windah-live4/` and on Drive `GTA6/live3-2026-11-19/` and `GTA6/live4-2026-11-20/`. Each hour has been scanned.
- **Idea lists** (7 categories per hour, with timestamps and NSFW notes) are in `tools/wizzclip/campaigns/motionklip/windah-gtavi-ideas-live3-live4.md`.
  - Top picks: **F1** Bigfoot found ("guys, clip, clip!", the payoff to our bigfoot clip; cut the rifle aim at about 216 s of `stream-2315-0015`), **D1** "membersihkan perahu, yay… lebih seru dari sepatu", **C2** "Jasonnya ganteng… clip that", **E1** Windah's love song for Jason and Lucia, **H1** "ayang gua sekarat… walaupun udah ditanggung BPJS".
  - The user hasn't picked yet. Check that other clippers haven't posted a moment before cutting it.
- **Windah says restreams of his live on TikTok are not OK** ("jangan gitu… ngambil terang-terangan", #4 hour 3 at 51:45). That's about restreaming the whole live, not campaign clips.
- **New Wizz Clip video `map-leonida`** (own content, not MotionKlip):
  - What it is: "6 LOKASI BESAR DI GTA VI", a camera tour over Rockstar's official Leonida map poster. Each region gets a Volt ring and Rockstar's official clip of it, then a recap and the cover card.
  - It's inspired by youtube.com/shorts/QXmr8D9HNRk, which the user picked.
  - **Tool:** `tools/wizzclip/map/render.mjs` (`fetch|build|check|stills|render <id>`). The data is in `tools/wizzclip/map/leonida/` (`video.json`, `places.json` with poster pixel coordinates).
  - **Assets:** the poster and clips come from rockstargames.com/VI and are cached in `.cache/wizzclip/map/rockstar/`, not in git. `fetch` downloads them again.
  - **Output:** `out/wizzclip/map-leonida.mp4` (30.4 s) plus `map-leonida-caption.txt` (5 hashtags, credit "Peta, nama lokasi & gambar: Rockstar Games").
  - **Audio:** at the user's request (21 Nov) there's **no music bed**, only whoosh and pop effects, not loudness-normalised, peaking around −9 dBFS. The user adds the sound on the platform.
  - Not posted yet.
- **Moved to `out/wizzclip/uploaded/` on Windows:** sepatu2, kakatua and bigfoot, to match WSL.

**Changed on 19 Nov 2026, ~19:50-20:00 (WSL): bunga and sepatu2 rendered.**
- Rendered `out/wizzclip/windah-gtavi-bunga.mp4` (32.3 s, -14.0 LUFS) and `windah-gtavi-sepatu2.mp4` (28.3 s, -13.9 LUFS) from Drive `clip-src` with no recipe changes. Frames checked.
- Masters copied to `G:\Other computers\My Laptop\out\wizzclip\`. The captions there already existed from Windows, so they were not overwritten; WSL copies are in `out/wizzclip/`.
- Not posted yet. Suggested order: sepatu2 first (sequel to sepatu), then bunga at least 2 h later.

**20 Nov 2026 ~10:30-11:30 (WSL; the Windows laptop is off, so work continues here): kakatua and bigfoot got 0 views; A13 checked.**
- **Posted:**
  - kakatua at 07:48 and bigfoot at 07:50 (2 min apart, which breaks the 2 h rule).
  - At ~10:30 both had **0 views**. TikTok Studio and the app show no "under review" or "not eligible for For You" notice. Analytics only says "Your video data is being processed."
  - The rest of the account is fine: sepatu2 (posted 20:04) 464 views, bunga 163.
  - Likely cause: duplicate moments (other MotionKlip clippers posted the same scenes first) plus the back-to-back posting.
  - Plan: if still 0 at ~12:00, set both to "Only me". Do not re-upload the same files.
- **Lesson:** before posting a moment, check that other clippers haven't already posted it. Post one clip at a time, at least 2 h apart. Cut shots with a body or a weapon prompt instead of blurring them.
- **Files:** moved kakatua, bigfoot and sepatu2 (videos and captions) to WSL `out/wizzclip/uploaded/`.
- **Day-2 recording on WSL:** copied `stream-1700-1800.mp4` from Drive to WSL `.cache/wizzclip/windah-live2/`. `hour_scan.py` style whisper calls need a numpy array on WSL, because WSL's PyAV rejects `metadata_errors`.
- **A13, transcribed on WSL:**
  - Windah dresses Jason at a thrift clothes store for the Lucia surprise date, t ≈ 2650-2930 s (17:44:23-17:49).
  - t 2658 is the bunga line, already used.
  - From 2690 he tries a shirt ("Oh my god, aku suka. Kalian suka?") and picks brown leather shoes ("perpaduan biru dan coklat, klasik", 2767-2778).
  - Pants from 2780: "skinny jeans masih jaman ga sih guys?" (2866), "udah cukup, udah ganteng" (2888), "jelek jelek, lu yang jelek" (2896), "si ganteng banget Jason kita" (2900).
  - Watch, from 2910: "ga usah hedon-hedon banget" (2918), "hitam aja, klasik" (2926).
  - There is no explicit "cowok vs cewek" line in this window.
  - Suggested hook: "WINDAH JADI STYLIST JASON / BUAT KENCAN SAMA LUCIA", as a sequel to bunga. Not built yet; waiting on the user.

**20 Nov 2026 ~07:45 (WSL): kakatua and bigfoot rendered.**
- Rendered `out/wizzclip/windah-gtavi-kakatua.mp4` (30.2 s, -14.0 LUFS) and `windah-gtavi-bigfoot.mp4` (29.2 s, -14.0 LUFS) from Drive `clip-src` with no recipe changes. Frames checked: the bigfoot dock blur is in place, and the ending text overlaps the previous subtitle for only about one frame.
- Masters copied to `G:\Other computers\My Laptop\out\wizzclip\`. The Windows captions were already there; copied them byte-for-byte into WSL `out/wizzclip/`.
- Not posted yet. Order: kakatua now, bigfoot 2 h later (other clippers have the same moments); then sepatu2 if it is not up yet.

**20 Nov 2026 ~06:20 (Windows): two more short day-2 recipes. Render on WSL; sources are on Drive `clip-src`.**
- **Render:**
  ```
  git pull
  for s in kakatua bigfoot; do mkdir -p .cache/wizzclip/windah-gtavi-$s; cp "/mnt/g/My Drive/GTA6/clip-src/windah-gtavi-$s.mp4" .cache/wizzclip/windah-gtavi-$s/source.mp4; python tools/wizzclip/wizzclip.py recipe windah-gtavi-$s; done
  ```
  Captions: Windows `out/wizzclip/windah-gtavi-{kakatua,bigfoot}-caption.txt`.
- **`windah-gtavi-kakatua`** (idea A6, 26.2 s + outro): hook "ALHAMDULILLAH BERHASIL NYOLONG / EH, GAK PANTES WKWK" (Audex 58). Beats: the opener line, then the viewer DM about the mystery, "gue orang pertama yang dapet 1400 dolar misteri burung kakatua, jangan kasih tau siapa-siapa", and "burungnya nggak bisa dibebaskan… ditakdirkan dikurung".
- **`windah-gtavi-bigfoot`** (idea B18, 25.15 s + outro): hook "WINDAH NYARI BIGFOOT / SAMPE MINTA DISPOILERIN". Beats: "nyari Bigfoot buang waktu… spoilerin aja", then the Bigfoot questions from the boat and the dock, ending on a freeze with "...DAN BIGFOOT-NYA TETEP GAK KETEMU WKWK".
  - **Violence check:** the beach line was dropped because a body lies in blood there. The dock cut has its lower-left blurred to hide a body and a `.38 REVOLVER` pick-up prompt.
- **Built the same way as sepatu2:** scratchpad `mk_day2.py` (now also supports a `blurs` box per cut). Sources are re-encoded 1080p30 parts joined in output order, so every cut is in source order on one input. Both were test-rendered on Windows and their frames checked.
- **Context:** other MotionKlip clippers are clipping the same kakatua and Bigfoot moments (Discord, 20 Nov ~05:00), so post these soon, 2 h apart.

**19 Nov 2026 ~20:00 (Windows):** `bunga` POSTED at ~19:59. Its master and caption are moved to `out/wizzclip/uploaded/`. Next: `sepatu2` at ~22:00 or later (2 h rule). Record bunga's 1 h and 2 h stats; it is the first short-format clip, so compare avg watch and % full with the 45-60 s clips.

**Changed on 19 Nov 2026, ~16:20-19:50 (Windows): day-2 stream recorded and scanned; two short Wizz Clip recipes; HotWizz #12 perampasan rendered.**
- **Render on WSL:** `bunga` and `sepatu2`. Sources are already on Drive `GTA6/clip-src/`.
  ```
  git pull
  for s in bunga sepatu2; do mkdir -p .cache/wizzclip/windah-gtavi-$s; cp "/mnt/g/My Drive/GTA6/clip-src/windah-gtavi-$s.mp4" .cache/wizzclip/windah-gtavi-$s/source.mp4; python tools/wizzclip/wizzclip.py recipe windah-gtavi-$s; done
  ```
  Captions are in Windows `out/wizzclip/windah-gtavi-{bunga,sepatu2}-caption.txt` (5 hashtags):
  - bunga: "Dibilang bunganya ketinggalan, padahal udah dikirim ke rumah buat surprise Lucia 😭 Windah sampe ngegas ke bocil wkwk / Kalian pernah bikin surprise buat ayang? 👇"
  - sepatu2: "Hari kedua masih disuruh ke toko sepatu 😭 Windah janji "di akhiran", eh streamnya keburu selesai wkwk / Besok jadi ke toko sepatu gak nih? 👇"

  Each caption ends with "Clip dari live Windah Basudara main GTA VI." and `#windahbasudara #GTAVI #windahGTAVI #motionklip #ezklip`. Post at least 2 h apart.
- **New recipes in the short format (24-28 s, payoff first):**
  - `windah-gtavi-bunga` (idea A16, 28.3 s + outro): viewers say he forgot Lucia's flowers; he had them delivered home as a surprise. It opens on "kalian nggak pernah pacaran, gak pernah bikin surprise, ini bocil-bocil".
  - `windah-gtavi-sepatu2` (idea B16, 24.3 s + outro): a sequel to the posted sepatu clip. Chat still sends him to the shoe store, he says "di akhiran", and the stream cuts off. It ends on a 1.6 s freeze with "...DAN STREAMNYA KEBURU SELESAI WKWK".
  - Both were generated by scratchpad `mk_day2.py`. Sources are re-encoded 1080p30 sections, so local times are exact. Both were test-rendered on Windows and their frames checked.
- **Why the short format:** stats at 19:17 (screenshots):

  | Clip | Age | Views | Avg watch | Full |
  |---|---|---|---|---|
  | sepatu | ~7 h | 1,550 | 10.8 s | 1.26% |
  | mandy-v3 | ~3.7 h | 516 | 11.1 s | 1.05% |
  | chase | ~3.6 h | 542 | 7.4 s | 1.14% |

  All three flattened after the first push. Viewers leave at about 10 s in 45-60 s clips, and none is near the 5K minimum. Make clips 20-30 s.
- **Day-2 stream `QSPPyA1736U`** (started 17:00:13 WIB, 1080p60, ended unexpectedly at about 18:50):
  - `tools/wizzclip/live_hourly.sh` recorded `stream-1700-1800.mp4` (3600 s) and `stream-1800-1852.mp4` (2995 s).
  - Files are in `.cache/wizzclip/windah-live2/` and Drive `GTA6/live2-2026-11-19/`. Local t = seconds after the file's start (17:00:13 or 18:00:13).
- **New `tools/wizzclip/hour_scan.py IN OUT`:** writes a whisper-small transcript, loudness peaks and 20 s contact sheets, about 12 min per hour on Windows. `scan_next.sh OUT` waits for the next `live_hourly.sh` batch and scans it.
  - The user wants a 7-category idea list after each hour (mission, best moment, reaction, achievement, NSFW, first time, viewers) and picks at most 2 per recording.
  - Day-2 lists are A1-A19 and B1-B18 in this session. Unused strong ones:
    - A13: cowok vs cewek at the clothes store, 17:45:03
    - B1: "kriminal date", 18:23:48
    - A4: Jason learns he has a son, then "gua sama Agnes banget", 17:52:40 and 17:56:15
    - B9: bedroom-scene reaction (needs blur), 18:27:40
- **HotWizz #12 `perampasan`:** the DPR passed the bill on Thu 19 Nov (detik, DDTC, Warta Ekonomi).
  - Switched to variant A: hook "DPR resmi mengesahkan…", stamp DISAHKAN DPR, hook photo Puan Maharani (plenary chair), cover "UU PERAMPASAN ASET".
  - Voiced: Cartesia, 52.9 s, `voice-lines/` committed.
  - Rendered: `out/29-perampasan-short.mp4`, 53.9 s, -14.0 LUFS. Caption: `out/caption/29-perampasan-caption.txt`, 641 chars.
  - Not posted yet as of 19:50.

**Research 18 Nov ~15:00 (WSL): RUU Perampasan Aset, next HotWizz candidate (not built).** Tingkat I approved Wed 18 Nov (Komisi III + pemerintah, all 8 fraksi); plenary planned **Thu 19 Nov** (may move if Bamus postpones). New title "RUU Perampasan Aset Terkait Tindak Pidana Korupsi dan Tindak Pidana Lainnya"; seizure without waiting for a criminal verdict, through court; scope includes investasi bodong / saham bodong; assets go back to victims, then public use; good-faith third parties protected; 397 DIM. Notes and source tags: `.cache/research/2026-11-18/perampasan-aset.md` (WSL only). Wording conflict: "tanpa putusan pidana" (CNBC, suara) vs "tanpa tuntutan pidana" (kumparan): say "tanpa menunggu putusan pidana" until the bill text is out. Not found anywhere: value threshold, unexplained wealth, objection rights, compensation mechanism, agency name. Plan: build as HotWizz, post right after the plenary (stamp DISAHKAN), comment question "Setuju aset koruptor disita tanpa nunggu vonis?"; keep 3-4 h from any GTA launch clip.

**Changed on 19 Nov 2026, ~11:50-13:55 (WSL): sepatu rendered and posted; it's the first Windah clip to take off.**
- **sepatu recipe fixes:**
  - The loudnorm settings had a typo, `offset=-0.55,linear=true`. It is now `:linear=true`.
  - The single-input graph opens on a late cut, so ffmpeg buffered every decoded frame up to it. It used about 7 GB and the work laptop's out-of-memory killer stopped it.
  - Cuts 1-2 now come from a separate seeked input 3 (`-ss 120 -t 12`, trim times minus 120), so input 0 is read in order.
  - **For future recipes:** keep cuts on one input in source order. Give any out-of-order cut its own seeked input.
- **Render result:** `out/wizzclip/windah-gtavi-sepatu.mp4`, 46.4 s, -14.0 LUFS, copied to `G:\Other computers\My Laptop\out\wizzclip\`. The caption is written locally from the text below.
  - The caption has 7 hashtags. The campaign rule allows at most 5, so `#GTA6 #fyp` should come off.
- **sepatu posted 12:20** (moved to `uploaded/` on WSL; move the G: copy too).
  - At 1.5 h (13:51): 1,277 views, 57 likes, 1 save, avg watch 11.1 s of 46.4 s (24%), 1.49% full, still climbing.
- **fishing-clean at 3.2 h (13:51):** 177 views, 8 likes, avg watch 7.5 s, 0% full.
- **Lesson:** joke or running-meme hooks ("udah beli sepatu, masih disuruh lagi wkwk", opening on the payoff line) beat "Windah's first X" hooks. house and fishing stalled at about 200 views.
- **New order:** hold the next post while sepatu spikes, then post mandy-v2 (joke hook) before lucia and chase. Claim sepatu near 50K views, or when it stops growing, in `#claim-reward-windah-gtavi`. The claim is one-time, at the views counted on submission.
- **Discord:** Claude in Chrome works from the WSL session with Windows Chrome. Clip links go in Motion Klip `#windah-gtavi-share-link`.

**Changed on 19 Nov 2026, ~15:20-15:45 (WSL): mandy-v3 rendered; mandy-v3 and chase posted; the upload queue is empty.**
- **mandy-v3 render:** `out/wizzclip/windah-gtavi-mandy-v3.mp4`, 59.2 s, -14.0 LUFS, copied to `G:\Other computers\My Laptop\out\wizzclip\`.
  - Checked the torso blur at 15.6-17.4 s and 29.6-31.2 s (it covers her and follows her), the close-up at ~32 s, and the title with emoji. All good.
- **Posted (user, ~15:40):** mandy-v3 and chase-sensor-blur.
  - On WSL both are moved to `out/wizzclip/uploaded/`; the mandy caption was copied as `windah-gtavi-mandy-v3-caption.txt`.
  - **On Windows, move the G: copies too.**
- **Deleted (user):** `windah-gtavi-lucia-jason-clean-sensor-blur.mp4` ("we don't need it anymore").
  - Deleted on WSL. The G: copy is still there; delete it on Windows.
  - lucia-jason will not be posted.
- **Nothing left to upload.** `out/wizzclip/` holds only older versions of chase, lucia and mandy.
- **Next clips:** from tonight's 17:00 stream (`live_hourly.sh` on Windows). Use joke or meme hooks, as sepatu did.

**Changed on 19 Nov 2026, ~14:30-15:30 (Windows): `windah-gtavi-mandy-v3` recipe (render on WSL); live recorder for tonight.**
- **mandy-v3** (v2 kept). The user asked for this:
  - New hook: "JADI TUKANG PIPA NYA MANDY 🔥🔥 / GTAVI WINDAH". Line 1 is Audex 56 and left-aligned, so the text and the emoji PNG sit centred together.
  - Two added moments, as file times in `stream-1944-2100.mp4`. **Only Mandy's torso is blurred** (shoulders to upper thighs); her face, arms and legs stay sharp (user):
    - **34:10-34:22:** cut C now starts at local 280 instead of 285.2. Mandy walks behind Jason at local 283.3-285.5, and her torso is box-blurred.
    - **36:40-36:46** (local 430-436): new cut. Her torso is blurred with moving boxes, keyframed every 0.5 s (`KF` in the description).
    - **Then 36:44-36:46.5 again** as a close-up of Windah's facecam for his reaction (output 31.35-33.85). It comes from its own seeked input 4 (`-ss 434 -t 3`). Behind it, the small original facecam is blurred. The "ahh" meme sound (`tools/wizzclip/sfx/ahh.mp3`, supplied by the user from TikTok) plays over the close-up, with the game audio ducked about 8 dB.
    - Windah is silent in both new parts (game dialogue only), so they have no captions.
  - Main clip 55.15 s + 4 s outro. Input 0 stays in source order (`-ss 65 -t 560`). Loudnorm is re-measured.
  - Source is unchanged: Drive `clip-src/windah-gtavi-mandy.mp4`.
  - Checked through the recipe graph itself: the C blur, the 430-436 torso boxes, the close-up replay, and the title with emoji.
  - Use the mandy caption.
- **Work laptop:**
  ```bash
  git pull
  .venv/bin/python tools/wizzclip/wizzclip.py recipe windah-gtavi-mandy-v3
  ```
  The source is already in `.cache/wizzclip/windah-gtavi-mandy/`. If it isn't, copy it from clip-src as before. Check the blur at output 15.5-17.7 s and 25.4-31.3 s (the boxes move with her), and the close-up at 31.4-33.8 s. Post v3 instead of v2.
- **Live recorder:** `tools/wizzclip/live_hourly.sh` (new) records Windah's stream "GAMEPLAY #2" (`QSPPyA1736U`, scheduled for 17:00 WIB). It runs `live_range.py` once per finished hour, saves `stream-HHMM-HHMM.mp4` to `.cache/wizzclip/windah-live2/`, and copies each file to `G:\My Drive\GTA6\live2-2026-11-19\`. The log is `hourly.log` in the same folder. It is running on Windows.
- sepatu (posted 12:20) and gta6-1hari were moved to `out/wizzclip/uploaded/` on Windows. The sepatu caption is trimmed to the 5 campaign hashtags.

**Changed on 19 Nov 2026, ~11:30-12:30 (Windows): new clip `windah-gtavi-sepatu` (recipe only, render on WSL).**
- Running joke from the launch stream: viewers keep asking Windah to find a shoe store, even after he already bought shoes. Hook (user): "WINDAH UDAH BELI SEPATU / MASIH DISURUH LAGI WKWK" (Audex 76). 8 cuts, main 42.30 s + 4 s outro. It opens on the payoff, 20:13 "Kenapa jadi toko sepatu terus?", then goes in order: the promise (18:43), the shoe store (19:47), "udah gua penuhi" (19:48), "serba salah… gak enjoy" (21:02), the tattoo-logo mix-up (21:07), "misi pencarian sepatu gagal… asbun sotoy" (21:11). No swears and no guns. `asetpts` is already in the recipe. Section offsets are in the recipe description.
- Source: 6 stream-copy sections joined, 195 MB, in Drive `G:\My Drive\GTA6\clip-src\windah-gtavi-sepatu.mp4`. Caption: `out/wizzclip/windah-gtavi-sepatu-caption.txt` (Windows, 244 chars):
  ```
  Udah dibeliin sepatu, masih disuruh cari toko sepatu lagi 😭 Windah sampe serba salah wkwk

  Kalian tim misi atau tim toko sepatu? 👇

  Clip dari live Windah Basudara main GTA VI.

  #windahbasudara #GTAVI #windahGTAVI #motionklip #ezklip #GTA6 #fyp
  ```
- **Work laptop:**
  ```bash
  git pull
  mkdir -p .cache/wizzclip/windah-gtavi-sepatu
  powershell.exe Copy-Item "'G:\My Drive\GTA6\clip-src\windah-gtavi-sepatu.mp4'" "'$(wslpath -w .cache/wizzclip/windah-gtavi-sepatu)\source.mp4'"
  .venv/bin/python tools/wizzclip/wizzclip.py recipe windah-gtavi-sepatu
  ```
  Then copy the master to `G:\Other computers\My Laptop\out\wizzclip\`. Check stills at 0, 12 and 38 s. Queue it after mandy-v2 (~18:35), or earlier if a clip stalls.
- 2.6 h house-clean stats are logged below. fishing-clean was posted ~10:37.

**Changed on 19 Nov 2026, ~06:30-09:30 (WSL): all 5 Windah clips rendered; censored, blurred and Mandy v2 versions; house posted.**
- **ffmpeg 4.4 fix (work laptop):** after `loudnorm ... linear=true`, ffmpeg 4.4 wrote AAC timestamps that left only 2.2 s of audio in the mp4. `,asetpts=N/SR/TB` is now appended before `[a]` in `windah-gtavi-{chase,mandy,house-clean,fishing-clean,lucia-jason-clean}.json`. Add it to new recipes, or move it into `wizzclip.py`. On this ffmpeg, libass can't draw colour emoji, so emoji go in as a PNG overlay.
- **Rendered** to `out/wizzclip/` and copied to `G:\Other computers\My Laptop\out\wizzclip\`:
  - `windah-gtavi-chase`, `mandy`, `house-clean`, `fishing-clean`, `lucia-jason-clean`.
  - `-sensor` versions (1 kHz beep over the spoken swears, -14 LUFS):
    - `chase` at 3.85-4.40, 16.45-16.85 and 20.32-20.80 s.
    - `lucia-jason-clean` at 25.55-26.05 s.
  - `-sensor-blur` versions (also mosaic the in-game subtitle swears; band y1192-1220):
    - `chase` boxes x,w,start,end: 378,36,3.7,6.1; 532,48,15.2,18.1; 452,37,20.25,20.8; 602,71,39.8,40.45.
    - `lucia` boxes: 517,36,25.1,27.3; 545,31,42.6,44.35.
  - `mandy`, `house` and `fishing` have no swears.
  - The sensor and blur passes are ffmpeg one-offs, not recipes.
- **`windah-gtavi-mandy-v2`** (new recipe and .ass):
  - Hook "BENERIN PIPA NYA / MANDY??" plus 🔥🔥, drawn from `tools/wizzclip/recipes/emoji-fire2.png` and overlaid at (665,514).
  - Uses the mandy caption.
- **Upload queue:** fishing-clean (~11:00), lucia-jason-clean-sensor-blur (~14:00), chase-sensor-blur (~17:00 if the earlier ones have slowed), mandy-v2 (20 Nov morning). Space posts ~3 h apart. **Changed 19 Nov 10:35 (user): Wizz Clip posts every 2 h** → **fishing-clean posted ~10:37** (user; master + caption moved to `out/wizzclip/uploaded/` on Windows, house-clean too), lucia-jason-clean-sensor-blur ~12:35, chase-sensor-blur ~14:35, mandy-v2 ~16:35.
- **Posted:** `windah-gtavi-house-clean`, 19 Nov 07:51, moved to `out/wizzclip/uploaded/` on WSL. **Move the G:/Windows copy too.**
  - At 1.5 h (09:27): 41 views, 3 likes, avg watch 8.0 s of 41.9 s, 0% full, 0 followers.
  - At 2.6 h (10:29): 211 views (114 in the last hour, still rising), 4 likes, 0 comments/shares/saves, avg watch 8.8 s (21%), 1.44% full, 0 followers.
  - It stalled in TikTok's first test audience. The opening line "OKE, KITA COBA" is setup, not a hook.
  - If fishing also stalls under ~100 views, post chase before lucia.

**Changed on 19 Nov 2026, ~05:00-06:30 (Windows): new clean clip design; Windah `chase` + `mandy` recipes ready, RENDER THEM ON THE WORK LAPTOP.**
- **Render on the work laptop (WSL).** This laptop is too slow, and the work laptop can't reach YouTube, so clip sources travel through Drive `G:\My Drive\GTA6\clip-src\`. That folder holds the exact sections each recipe uses, cut with stream copy: `windah-gtavi-chase.mp4` 201 MB, `windah-gtavi-mandy.mp4` 264 MB, and `GTAVI_OutroVideo.mov` (not in git). Set the big `stream-*.mp4` files to online-only there. Steps:
  ```bash
  git pull
  mkdir -p .cache/wizzclip/windah-gtavi-chase .cache/wizzclip/windah-gtavi-mandy .cache/wizzclip/windah-gtavi
  powershell.exe Copy-Item "'G:\My Drive\GTA6\clip-src\windah-gtavi-chase.mp4'" "'$(wslpath -w .cache/wizzclip/windah-gtavi-chase)\source.mp4'"
  powershell.exe Copy-Item "'G:\My Drive\GTA6\clip-src\windah-gtavi-mandy.mp4'" "'$(wslpath -w .cache/wizzclip/windah-gtavi-mandy)\source.mp4'"
  powershell.exe Copy-Item "'G:\My Drive\GTA6\clip-src\GTAVI_OutroVideo.mov'" "'$(wslpath -w .cache/wizzclip/windah-gtavi)\GTAVI_OutroVideo.mov'"
  .venv/bin/python tools/wizzclip/wizzclip.py recipe windah-gtavi-chase
  .venv/bin/python tools/wizzclip/wizzclip.py recipe windah-gtavi-mandy
  # the 3 earlier clips remade in the clean design (old versions kept):
  for s in house fishing lucia-jason; do mkdir -p .cache/wizzclip/windah-gtavi-$s-clean; powershell.exe Copy-Item "'G:\My Drive\GTA6\clip-src\windah-gtavi-$s-clean.mp4'" "'$(wslpath -w .cache/wizzclip/windah-gtavi-$s-clean)\source.mp4'"; .venv/bin/python tools/wizzclip/wizzclip.py recipe windah-gtavi-$s-clean; done
  ```
  Output goes to `out/wizzclip/windah-gtavi-{chase,mandy}.mp4`. The captions are in `out/` on the Windows laptop only, which isn't in git, so the text is copied below. Neither recipe has been run end to end; only single-frame stills and the audio loudness pass were checked. After rendering, check the hook at 0 s, the A/V sync and the cut edges, and copy the masters to `G:\Other computers\My Laptop\out\`. Future clips follow the same flow: cut the section here to `clip-src`, and send the recipe through git.
- **New clip design** (user's references 19 Nov, a MotionKlip clip they called "clean"; mock `.cache/wizzclip/_refs/nov19/mock.png`):
  - Solid Ink background. The whole 16:9 gameplay frame uncropped at 1080x608, at y656; Windah's facecam stays inside the frame, with no split panel and no blur.
  - Hook = a short written title, not a voiceover or quote. Audex 92, Paper line plus Volt line, bottom-anchored at (540,600), on screen for the whole main clip.
  - Volt one-line word captions, Audex 72, at (540,960).
  - Mist credit line "WINDAH BASUDARA · GTA VI" at y1290.
  - Campaign watermark, then the outro.
- **`windah-gtavi-chase`** (idea #13, first car chase mission, 21:29–21:31 WIB):
  - 40.4 s plus 4 s outro, 11 cuts. Hook "MISI KEJAR-KEJARAN / PERTAMA WINDAH". It ends on "Ini baru misi! Ngapain nyari sepatu? Kejar-kejaran gini dong!"
  - Sensitive moments: shooting-back talk with the gun HUD at 6–13 s, "aim" at 26–33 s, and in-game subtitles "fucking balls" (~17 s) and "goddamn" (last frame).
  - Caption: `Akhirnya Windah yang ngejar, bukan dikejar! 🚗💨 Misi kejar-kejaran pertama Windah di GTA VI: ngejar Arnold, nyetir sambil ngebidik, sampai nyeletuk "ngapain nyari sepatu? Kejar-kejaran gini dong!" 😂 Cuplikan dari live stream peluncuran GTA VI.` + `Sumber: YouTube Windah Basudara` + the 5 tags.
- **`windah-gtavi-mandy`** (idea #11, Pipe Work mission, 20:14–20:24 WIB):
  - 41.45 s plus 4 s outro, 6 cuts. Hook "MISI DI RUMAH / MANDY". It runs from "Mandy cakep" to the plumber-film joke, "kenapa pake bikini", Mandy paying, and ends on "mending gua makan apelnya Mandy, gratisan apel".
  - Sensitive moments: innuendo at 3.8–12.2 s and the bikini line at 12.2–20.2 s (~1 s of Mandy in a bikini). Both happen over the pause menu, so about 16 s is a menu backdrop: watch whether it holds.
  - Caption: `Windah dapat misi jadi tukang pipa di rumah Mandy 😂 Dari "Mandy cakep" sampai nyeletuk "mending gua makan apelnya Mandy, enak nih gratisan apel!" Cuplikan misi Pipe Work dari live stream peluncuran GTA VI.` + `Sumber: YouTube Windah Basudara` + the 5 tags.
- **`-clean` remakes of the 3 unposted clips** (`windah-gtavi-{house,fishing,lucia-jason}-clean`): the old split-layout recipes, outputs and captions are kept; the user asked to keep the old versions.
  - Same cuts, audio, caption text and loudnorm values as the old versions. The captions are re-split into one-line events; split timings are estimated by letter count, so watch for small drift.
  - Hooks:
    - "TOUR RUMAH PERTAMA / WINDAH DI GTA 6" (user's wording, line 1 at Audex 80)
    - "WINDAH DAPET IKAN / PERTAMA KALI DI GTA 6" (user's wording, line 2 at Audex 77)
    - "PERTAMA KALI JADI / LUCIA & JASON"
  - Lengths: 41.8 / 48.9 / 48.3 s with the outro.
  - Sources in `clip-src`: small stream-copy sections of the old sources, 57 / 113 / 26 MB. The lucia-jason source is two sections joined; fishing uses the re-synced source. The offsets are in each recipe's description.
  - Captions: `out/wizzclip/*-clean-caption.txt` on Windows, copied unchanged from the old ones. Each is the first line below + `Sumber: YouTube Windah Basudara` + `#windahbasudara #GTAVI #windahGTAVI #motionklip #ezklip`:
    - house: `Windah keliling rumah Jason di GTA VI pertama kali dan terus bilang "attention to detail-nya gila" 🏠🔥 Kulkas, botol, buku, sampai saklar lampu semua ada!`
    - fishing: `Pertama kali mancing di GTA VI, Windah langsung dapat ikan pertamanya, lalu dilepas lagi karena "ngga tega".`
    - lucia-jason: `Windah pertama kali main GTA VI jadi Lucia, lalu jadi Jason. Dari "gue gerakin kamera" di penjara sampai "gila, detail banget, guys!" di atas kapal.`
  - Lucia-jason still has an in-game "fuck" at ~26 s and "shit" at ~43 s.
- The YouTube auto-captions of the whole stream are in `.cache/wizzclip/windah-gtavi/scan/subs.txt` (`seconds WIB-time text`; sq = seconds since 18:30:31). Grep them to find clip moments.

**Changed on 18 Nov 2026, ~23:00-23:25 (Windows): Windah's launch stream complete in Drive.**
- Stream `45r3OyaxvFE` ended ~22:34 (`post_live`, 14632 s). Last part downloaded with `live_range.py` (fragments 12569–14632) by the user in PowerShell with `COOKIES_BROWSER=firefox CONCURRENCY=1`: YouTube started showing "Sign in to confirm you're not a bot" to this laptop after the night's requests, so cookies are needed. `CONCURRENCY=4` crashed the audio part (`…part-FragNN` not found); post-live video fragments carried absolute timestamps in a separate download (start 12569 s), but the merged file from one run starts both tracks at 0.
- **`G:\My Drive\GTA6` = the whole stream, 4 synced files:** `stream-1830-1944.mp4`, `stream-1944-2100.mp4`, `stream-2100-2200.mp4`, `stream-2200-2234.mp4` (each checked: decodes, audio and video line up with the separate tracks at the same fragment).
- `live_range.py` gained env options `COOKIES_BROWSER`, `FORMAT`, `CONCURRENCY`. Leftover in `.cache/wizzclip/windah-gtavi/backfill2/` (108 MB partial from a stopped full download) can be deleted.

**Changed on 18 Nov 2026, ~22:10-23:00 (Windows): synced stream recordings via fragment ranges; 3 Windah clips restyled.**
- **New `tools/wizzclip/live_range.py`:** downloads one time range of a YouTube live stream as synced DASH (wraps yt-dlp's live fragment generator; fragment N = N s after stream start, verified exact). Use it for recording instead of the HLS `record.sh` (audio was 3 s early). Windah's stream `45r3OyaxvFE` started 18:30:31 WIB, so sq = seconds since then (21:00 = 8969).
- **`G:\My Drive\GTA6` now = 3 synced files, 18:30–22:00 with no gap:** `stream-1830-1944.mp4`, `stream-1944-2100.mp4`, `stream-2100-2200.mp4` (each checked; the 19:44 file matches the 18:30 file's audio and video at the same point). The out-of-sync `rec1942-h00`, `rec1956-h00`, `rec1956-h01` were deleted (Drive bin, 30 days).
- **Caption style (user, applies to all next renders):** hook + word captions in the middle, bigger, Volt #E6FC29 with Ink outline (hook Audex 108 px at y≈520, captions 88 px centred on the gameplay/facecam seam y≈830; facecam crop moved 40 px lower). `house`, `lucia-jason`, `fishing` re-rendered in it (old renders kept as `…-before-restyle.mp4` in their `.cache/wizzclip/windah-gtavi-*/`); `fishing` moved to the shared layout. Posted `open` unchanged.
- New clip idea #13: Windah's first car chase mission (not found in 18:30–21:00 frames).

**Changed on 18 Nov 2026, ~19:30-22:10 (Windows): MotionKlip "Windah GTA VI" campaign; launch stream recorded; 4 clips built; `windah-gtavi-open` POSTED ~22:07.**
- **Campaign** (Discord `#windah-gtavi-announcement` / `-bahan-dan-rules`): CPM Rp6.000 (Rp30.000 per 5K), min 5K, max 50K views/video, TikTok/IG/YT/X/Threads; Windah playing GTA VI only, gameplay + Windah; 4 s outro `GTAVI_OutroVideo.mov` at the very end (brief says 3 s); new watermark `campaigns/motionklip/watermark-windah-gtavi.png` (lower-left banner; differs from `watermark-motionklip.png`); hashtags `#windahbasudara #GTAVI #windahGTAVI #motionklip #ezklip`. Brief + MotionKlip server rules (`#📜┃rules`, rule H bans firearms/violence/gore/sexual) in `campaign.json` (`windah-gta-vi`, `server_rules`). **`windah-trailer-clip1` (not posted) uses the old watermark: re-render with the new one before posting.** User decision: render NSFW and swears unedited, list them, decide after watching.
- **Recording** of Windah's stream `45r3OyaxvFE` (started 18 Nov 18:30 WIB) to `G:\My Drive\GTA6` (Google Drive, syncs to the work laptop): `stream-1830-1944.mp4` (DASH via `--live-from-start`, synced), `rec1942-h00.mp4`, `rec1956-h00.mp4`, `rec1956-h01.mp4` (to 21:00; HLS recorder `.cache/wizzclip/windah-gtavi/record.sh`). **The HLS recordings have audio 3.0 s ahead of video** (measured on rec1942 vs the DASH file); rec1956-* likely too: replace from the VOD/DASH, and record with DASH next time. yt-dlp cannot download sections of a live stream ("cannot be partially downloaded").
- **Clips** (recipes `tools/wizzclip/recipes/windah-gtavi-*.json`, Sonnet agents): `open` (47.1 s, POSTED ~22:07, moved to `out/wizzclip/uploaded/`), `lucia-jason` (48.3 s; in-game "fuck" ~26 s, "shit" ~43 s), `fishing` (49.0 s; source re-synced by shifting video 3.0 s, `source-unsynced.mp4` kept; layout face-on-top differs from the others), `house` (41.9 s). Plan: fishing Thu 19 ~07:00-08:00, house ~12:00, lucia-jason ~19:00-20:00. Clip ideas list (12) in memory. Tool gaps: recipes can only reference `source`/`campaign:` inputs (outro via `campaign:../../../../.cache/...` hack); faster-whisper file decode crashes with the installed PyAV (pass a numpy array).
- **HotWizz #12 `perampasan`** (episodes/29_perampasan) researched and scripted (Opus agent), validated, NOT voiced: option A = wait for the paripurna Thu 19, switch the hook to the "disahkan" variant (in `script-short.md`) once two outlets report it, then voice (~790 credits, user approved) and render. New `people/habiburokhman.jpg` (KPU 2023, public domain).

**Analytics 18 Nov 20:47 (TikTok, user screenshot):** `gta6-1hari` (~9.3 h): **1,053 views** (345 at ~2 h; a second push after the first batch), 62 likes, 0 comments, 0 shares, 0 saves, avg watch **4.6 s of 18.41 s (25%)**, **5.16% full**, total play 1h29m29s, 0 new followers. First Wizz Clip past 1K, but no saves/shares/follows: viewers still leave early.

**Analytics 18 Nov 13:30 (TikTok, user screenshots):**
- **`badak` (HOTWIZZ #11) POSTED 07:38** (before `gta6-1hari`). Master moved to `out/uploaded/28-badak-short.mp4` (WSL; move the G:/Windows copy too). At ~6 h: **1,177 views**, 46 likes, **12 comments**, 5 shares, 2 saves, avg watch **13.8 s of 54.68 s (25%)**, 4.04% full, total play 4h57m, 0 new followers. Best HotWizz in a while and the most comments of any recent post: a quote fight (Hashim vs Andra Soni) plus an animal subject works.
- **`gta6-1hari` (posted 11:28, ~2 h):** 345 views, 14 likes, 0 comments, avg watch **3.5 s of 18.41 s (19%)**, 2.72% full. Viewers leave in the first beat: a countdown with no new fact is weak (every GTA account posts it). Next GTA clip needs a fact or a question on frame 0, not just a date.
- **`vc-nostalgia` (~41 h):** 226 views (189 at 15 h: dead), avg watch 10.0 s of 19.32 s (52%), **15.08% full**, 1 save. Best retention, no distribution.
- **`cutibersama` (KASUS #17, posted 17 Nov 20:20, ~17 h):** 709 views, 11 likes, 0 comments, 2 shares, 2 saves, avg watch **6.5 s of 64.09 s**, 1.31% full, 2 new followers. Same weak pattern as `phk` (5.7 s); also over the 60 s cap. Retention curve and Search vs For You still needed.

**Changed on 18 Nov 2026, ~09:00-12:00 (WSL): HOTWIZZ #11 `badak` RENDERED (not posted); Wizz Clip `gta6-1hari` POSTED; GTA 6 launch-week plan.**
- **28 `badak` (HOTWIZZ #11) "Badak Jawa Mau Dipindah"**: Hashim's idea (COP31 briefing, Thu 12 Nov) to move some Javan rhinos from TN Ujung Kulon to TN Alas Purwo (reason: tsunami); Gubernur Banten Andra Soni rejects ("Kita tidak berharap lahir Mustafa-Mustafa yang lain": Musofa, died 7 Nov 2025 after translocation); ESDM: the sea around TNUK is in a WUP (Kepmen 65.K/MB.01/MEM.B/2026, Pemprov Banten's proposal), the park is not, no permit; Kemenhut: Alas Purwo only a candidate site, nothing decided, Ujung Kulon stays the main habitat. Fact check with exact quotes S1-S32: `.cache/research/2026-11-18/badak.md` (WSL only); sources table and "Do not use" (Desy "5 anak dalam 8 tahun" is wrong, IUCN "<50" unverified, no named mineral/gold) in `script-short.md`.
  - 6 scenes, all hw-* templates; cover = the rhino (subject; `people/badak-jawa.jpg`, T. Dixon/ZSL 1884 London Zoo, public domain, not Ujung Kulon), hook + quote Hashim (`people/hashim.jpg`, Kemenhut RI COP29 candid, public domain), quote Andra Soni (`people/andra-soni.jpg`, Pemprov Banten 2025 portrait, public domain). Voice Nisa ~786 credits; `cartesia.say` ESDM, Djojohadikusumo.
  - **Master** `out/28-badak-short.mp4` (WSL + G: Drive): 54.68 s, 30 fps, -14.0 LUFS, -1.0 dBTP. Caption `out/caption/28-badak-caption.txt` (697 chars). Check by ear: Djojohadikusumo, ESDM, Mustafa. **Post today Wed 18** (newest facts 17 Nov), 3-4 h from `gta6-1hari`.
  - `new --format hotwizz-flash` numbered it `HOTWIZZ #10` (duplicate of `fotogibran`); fixed by hand to #11. The counter needs a look.
- **Wizz Clip `gta6-1hari` "GTA 6 TINGGAL 1 HARI" POSTED Wed 18** (user): `tools/wizzclip/news/gta6-1hari/news.json`, 18.4 s, no audio (user adds the sound), Extended Look shots only (parachute, night skyline, street race 1221.6, police SUV, J&L, airboat, sunset). Master + caption moved to `out/wizzclip/uploaded/` (WSL; copies on G: `out\wizzclip\`, move to `uploaded` on Windows). Record 1 h / 2 h views, avg watch, % full.
  - Extended Look on WSL: the user downloaded it on the phone (YTDown, 1080p, 1608 s = same timeline) into G: Drive; copied to `.cache/wizzclip/gta6-trailer/extended.mp4`. **WSL cannot reach YouTube**: the work network's Fortinet SSL inspection (issuer FGT61FTK22044482) breaks yt-dlp/curl; do not bypass it.
  - `render.mjs render` fails at the audio strip when `out/wizzclip/` does not exist (fixed by mkdir; the tool should create it). `\n` in a news `title` is ignored (HTML wrap); use a non-breaking space to keep words together.
- **GTA 6 launch week (user has no GTA 6/console: no gameplay guides).** X article "GTA 6 Drops in 6 Days. The Money Map…" (@mojeskoqq) saved to `.cache/research/2026-11-18/gta6-moneymap.md`; only its window 2 (launch-week search) fits, and that needs own gameplay. Plan: (1) review scores clip when the embargo lifts (reported 18 Nov ~18-19 WIB, unconfirmed): Metacritic/OpenCritic avg, 3-4 outlets, vs GTA V 97 / IV 98, Extended Look footage; (2) Thu 19 Windah launch-stream clip under MotionKlip (Windows); (3) official sales record / server issues only with an official number or 2 outlets.

**Changed on 17 Nov 2026, ~18:00-21:00 (Windows): KASUS #17 `cutibersama` RENDERED; Windah Trailer GTA VI clip BUILT; brief filled from Discord. Nothing posted.**
- **27 `cutibersama` (KASUS #17) "Cuti Bersama 2027: Cuti Kamu Dipotong?"**, follow-up to `kerja` (358K). New fact: Kemnaker Dirjen PHI & Jamsos Indah Anggoro Putri (sosialisasi UU 27/2026, YouTube "NgoPi SIK"; Kompas 16 Nov 07:21 quotes "Jawabannya tidak dipaksa", "berlaku bagi pemberi kerja (swasta), namun tidak mandatory"; detikJatim 16 Nov): cuti bersama is optional for private firms; if applied, Pasal 118(6) says it does not reduce annual leave. SKB 2027 (8 hari, signed 15 Sep, before the UU) still says it reduces leave; no adjustment announced as of 17 Nov. Sources S1-S7, "Jangan dipakai" and "Belum pasti" in `script-short.md`. **Open (user):** 24 Des 2026 cuti bersama angle (by the pasal's wording leave isn't cut if the firm gives the day; no official/outlet said so) left out of the narration.
  - Voice: Nisa + Muklis (Beni archived), 7 lines, 1,042 credits; `tighten.py` on all lines (69.8 → 63.1 s; backup `.cache/backup/27-cutibersama-voice-lines-before-tighten/`). Scenes by a Sonnet agent; stills checked 0-63.9 s (no empty frames, red only stamp/strike).
  - **Master** `out/27-cutibersama-short.mp4` (Windows): 64.07 s (over the 60 s target), 30 fps, -14.0 LUFS, -1.1 dBTP. Caption `out/caption/27-cutibersama-caption.txt` (529 chars). Check by ear: SKB "es ka be", HRD, Kemnaker, Pelindungan Ketenagakerjaan, word starts after tightening. Post an evening slot, 3-4 h from other posts.
- **MotionKlip "Windah Trailer GTA VI" brief** (Discord `#windah-trailer-gta-bahan-dan-rules`, read via Claude in Chrome on Brave): source is **Windah's own parody trailer** `diZ6-kQW_Ok` "GTA VI 100% AKU SIAP!" (2:48, posted 17 Nov 16:00 WIB), **not** the official Rockstar trailer (mod reminder); hashtags in order `#windahbasudara #windahtrailergta #motionklip #ezklip`; eligible from 17 Nov until budget ends; example angle "Windah mau main GTA VI aja sampe niat bikin trailer". Filled into `campaign.json` (+ `recipes`). Campaign watermark template is a Drive file (link in the brief), **not downloaded/compared yet**; the clip uses `watermark-motionklip.png`.
- **Clip `windah-trailer-clip1`** (recipe `tools/wizzclip/recipes/windah-trailer-clip1.json/.ass`, Sonnet agent): `out/wizzclip/windah-trailer-clip1.mp4`, 23.7 s, -13.9 LUFS; source `.cache/wizzclip/windah-trailer/source.mp4` (plain yt-dlp, no cookies). Segments (source s): 0-2.82, 12.8-18.0, 125.5-130.5, 142.3-150.75 + freeze; hook "WINDAH *NIAT* BANGET / BIKIN TRAILER GTA VI", tag "PARODI TRAILER BUATAN WINDAH BASUDARA", end card "WINDAH TRAILER GTA VI". Skipped Rockstar footage (2.85-6.5 s, end card) and the profanity at 8.6 s. Caption `out/wizzclip/windah-trailer-clip1-caption.txt` (211 chars, 4 hashtags). Open: score under dialogue can't be muted (Windah's own production). `.cache/wizzclip/windah-trailer/research.md` has two wrong timestamps (moments 3/5 are at 2:06 and 2:28, not 0:38/1:10).
- **Windah launch stream** `45r3OyaxvFE` "GTA VI SIAP TAMAT 100%" (Thu 19): advised not to download the full VOD; pull captions + chat replay, rank moments, download only sections (`--download-sections`), and clip only under a campaign or permission. Offered a `wizzclip.py scan` command (not built).

**Changed on 17 Nov 2026, ~17:45 (WSL): MotionKlip campaign "Windah Trailer GTA VI" found; build on Windows.**
- User's reference: TikTok @aidenjmfe6s `7708534565366746389` ("Radio GTA 6 Worth-it?", `#motionklip #windahbasudara #gta6`, posted 16 Nov 05:51 WIB, 69 s, 720x960, 100.9K views, 6.7K likes, 269 shares). Windah's GTA 6 stream: a chat question "radio on?", he says no (copyright, AdSense) and "gue siapin 300.000.000 juga buat clipper". Layout: static face cam over a GTA 6 "November 19, preorder now" background, white hook text ~2 s, chat inset ~15 s, word captions with one yellow word. Downloaded with `uvx yt-dlp` to `.cache/wizzclip/_refs/tt-ZSptuGtTr/` (WSL only; contact sheet `sheet.png`). YouTube is blocked on WSL (TLS certificate error), so the source stream cannot be fetched here.
- **Campaign** (Discord `#windah-trailer-gta-announcement`): CPM Rp10.000 (Rp20.000 per 2.000 views), min 2K, max claim 30K views per video, TikTok/Instagram/YouTube, Gopay or DANA; one claim per video at the views when submitted (claim near 30K). Added as brief `windah-trailer-gta-vi` in `tools/wizzclip/campaigns/motionklip/campaign.json`; `hashtags` and `source_youtube` are still null.
- **To do on Windows (user builds there):** read `#windah-trailer-gta-bahan-dan-…` (source links, exact hashtag order, watermark/length rules) and fill the brief; fetch the source with `.venv/Scripts/yt-dlp.exe`; `wizzclip.py cut` in our brand with the MotionKlip watermark, 30-45 s, our own moment (not a copy of the reference edit). Windah also streams launch day Thu 19 from ~11.00 WIB (YouTube's 24 h GTA 6 live).
- Note: commit `a2554dd` has a Claude co-author line against the CLAUDE.md rule; left as is (rewriting it needs a force push).

**Changed on 17 Nov 2026, ~12:00-13:00 (WSL): fresh topic research (no build yet).** Full notes (git-ignored, WSL only): `.cache/research/2026-11-17/hotwizz-kasus.md` and `wizzclip.md` (Opus agents; web search only, Rockstar/YouTube pages failed with a TLS error on WSL, so re-check time and price in a browser). Some cited 17 Nov articles are timed 13:35-14:49 WIB: recheck time-sensitive facts before building. Waiting on the user's pick of what to build first.
- **Breaking/week plan updates:** VP names not submitted; MPR moved the deadline to **25 Nov**, plenary to 9 Dec (detik, Kompas, CNN); Zulhas: VP to be a Gerindra cadre, no name. Listyo KKEP "dijadwalkan minggu depan", no date. Irjen Eko Hadi ethics hearing held 17 Nov, verdict pending. BSU still not paid (Kemenkeu admin). UMP deadline 21 Nov (UMK 25 Nov), no province yet. APEC Thu 19 dropped (no shock fact).
- **HotWizz candidates:** (1) "Dugaan makar kasus sadap presiden naik penyidikan" (Polri, 17 Nov ~13:35+, Liputan6/detik/Suara/JawaPos; no pasal or suspect named, never "Listyo tersangka makar"); (2) Eko Hadi verdict (only on an official verdict in 2 outlets; PTDH = "JENDERAL KEDUA DIPECAT"); (3) the 2 VP names when submitted.
- **KASUS candidates:** (1) bansos beras 30 kg + cek bansos November, "30 KILO BERAS GRATIS: NAMA KAMU ADA?" (Antara 13 Nov, Beritasatu; 33,2 juta penerima, 10 kg × 3 bulan, desil 1-4; stale ~30 Nov) replaces Wed's pure Perlinsos idea; (2) pemutihan pajak kendaraan, "DENDA PAJAK KENDARAAN KAMU BISA NOL — TINGGAL 13 HARI" (Sumut/Riau/Jatim to 30 Nov; Jakarta to 31 Des, denda only, Kepkaban e-0022/2026; drop Kalsel/Kaltim/Maluku single-source, Banten conflicting, no Jabar); (3) UMP 2027 on announcement; (4) Operasi Zebra 16-29 Nov "KAMU BISA DITILANG TANPA DICEGAT" (check fines against UU LLAJ); (5) CPNS 2026 (BKN: ~4th week Nov, 158.000 formasi).
- **Wizz Clip facts:** GTA 6 Thu 19 Nov 00.00 WIB, PS5/Xbox Series only; pre-load since 10 Nov, up to 212 GB; 30 FPS on all consoles incl. PS5 Pro (Newswire 10 Nov); PS Store ID Rp1.190.000 / Rp1.490.000 Ultimate; review embargo reported 18 Nov ~18:00-19:00 WIB (not confirmed); Game Awards nominees Wed 18 00.00 WIB; Windah in YouTube's official 24 h GTA 6 livestream Thu 19 from ~11.00 WIB; boxed copies with missing codes (reported). **Correction:** "Launch Trailer" `rz1B4B2yBZY` is from 15 Oct (has a shower scene to skip); newest official is "Pre-Load Now" `_yl5ELcmugI` (10 Nov, ~30 s). No public GTA 6 MotionKlip campaign found.
- **Wizz Clip ideas (15-25 s):** 915 MB → 212 GB Vice City vs GTA 6 split (Tue 17 ~20:00); review scores vs GTA V 97 / IV 98 (Wed 18 evening, if out); Tommy Vercetti nods (Thu 19 evening); GOTY nominee (Wed 18 morning, if nominated); Windah in the 24 h live (Thu 19 morning, Rockstar footage only); missing-code warning; 30 FPS on PS5 Pro (Fri 20). **`gta6-rilis`: drop as a standalone post** (the "not relevant" set); reuse its "Kamis 00.00 WIB" line as a beat.
- **Suggested schedule:** Tue 17 KASUS pemutihan 19:00-21:00 + Wizz Clip 915 MB ~20:00; Wed 18 HotWizz makar/Eko Hadi lunchtime (if confirmed), KASUS beras evening; Thu 19 VP names or Operasi Zebra; Fri 20/Sat 21 KASUS UMP.

**Analytics 17 Nov 2026, 12:02 WIB (WSL, from the user's screenshots):**
- `vc-nostalgia` (posted 16 Nov 20:51, ~15 h): 189 views, 7 likes, 0 comments, 0 shares, 1 save, avg watch **9.9 s of 19.3 s (51%)**, **13.66% full**, 0 new followers. Short clip beats `gta6-15hal` on retention (51% vs 21% of length, 13.7% vs 3.5% full), but views stall at the same ~180-190 ceiling: a new-account limit, not the content. Keep Wizz Clip news clips at 15-25 s.
- `phk` (KASUS #16, posted 16 Nov 19:25, ~16.5 h): 721 views, 11 likes, 0 comments, 0 shares, 5 saves, avg watch **5.7 s of 64.25 s**, **1.08% full**, 0 new followers. This is the weakest KASUS retention so far (saham 7.2 s, bsu 15.7 s): viewers leave inside the hook. Likely causes: a legal-term hook ("batal demi hukum") with no viewer stake on frame 0, and no search phrase (unlike bsu). The retention curve and traffic source (Search vs For You) are still needed.
- `gta6-15hal` (~30 h): 175 views (167 at 8 h: dead), 12 likes, 3 saves, avg 10.3 s, 3.54% full, 1 new follower.

**Changed on 16 Nov 2026, ~15:00-21:00 (Windows): KASUS #16 `phk` POSTED; Wizz Clip `vc-nostalgia` built and POSTED ~20:52; split-screen news template.**
- **`phk` (KASUS #16) posted** (user, Mon 16 evening). Master moved to `out/uploaded/26-phk-short.mp4` (Windows). `gta6-15hal` master + caption moved to `out/wizzclip/uploaded/`. To do for both: views at 1 h / 2 h, avg watch, % full.
- **Wizz Clip growth (user worried about it):** the user rejected search-question/fact ideas (PS4/PC, Bahasa Indonesia, price, preload, release time: "not relevant", everyone knows) and splitting the posted `gta6-15hal` ("dont split it"; do not re-cut posted videos). Picked **nostalgia**. Other directions offered, not picked: real place vs game, Indonesian hype/memes, launch-day streamer clips (campaign/permission only).
- **New `vc-nostalgia` "VICE CITY 2002 vs 2026" POSTED ~20:52 WIB:** `out/wizzclip/uploaded/news-vc-nostalgia.mp4` (19.3 s, no audio: user adds the sound; no licensed VC radio songs) + caption (324 chars, 5 hashtags). Split screen: Vice City top ("2002"), GTA 6 Extended Look bottom ("2026", user's choice of source), line on an Ink box over the seam. 7 pairs: airport intro vs parachute over the city (hook "Vice City, 24 tahun kemudian"), sunsets, night drive, sea chase, police, Tommy vs Jason & Lucia, comment question "Dulu main Vice City di mana? Rental PS2, warnet, atau PC?"; cover split over two sunsets. Record 1 h / 2 h views, avg watch, % full, comments (test: does short (19 s) beat `gta6-15hal`'s 20% avg watch / 3.2% full?).
- **Vice City footage:** Rockstar "Grand Theft Auto: Vice City - Anniversary Trailer" (`f_VBXRZuHTc`, 74 s, 720p, 2012 mobile release in the original look), age-gated: `.venv/Scripts/yt-dlp.exe --js-runtimes node --remote-components ejs:github --cookies-from-browser firefox -f "bv[height<=1080][ext=mp4]/bv[ext=mp4]" -o ".cache/wizzclip/vc-nostalgia/vc-anniv.mp4" "https://www.youtube.com/watch?v=f_VBXRZuHTc"` (user runs it with `!`; not in git). Shots are 1-1.3 s; skip 8-10 s, 33 s, 41 s (sexual content, club). Contact sheets in `.cache/wizzclip/vc-nostalgia/`. Shot boundaries sit ~0.1-0.2 s later than 1 fps/4 fps sheet labels: check each pre-cut clip for cuts (`ffmpeg -vf "select='gt(scene,0.25)',showinfo"` on `.cache/wizzclip/news/<id>/assets/clips/*.mp4`) before rendering.
- **New Extended Look windows:** sunset skyline 1570-1572.9, night speedboat 1561-1563.9, seaplane 1567-1568.4, night street race 1221.5-1225.5 (race HUD, cropped off in a split half), police SUV 847.1-849.4, J&L 1013.25-1016.9; 1215.75-1221 pool party and 1225.6+ club (skip).
- **Template `tools/wizzclip/news/render.mjs`:** beat `split: {top, bottom, labels?}` (two 1080x960 halves, label pills at y 340 / 1524, text box on the seam, up to 3 lines), `coverSplit`, top-level `splitLabels`, per-video `speed` 0.25-1 (slow motion for short shots; `win` = clean source seconds). Full-frame cuts keep their old cache key; `gta6-15hal` and `gta6-rilis` still build.
- **New on Rockstar's channel (seen in search, not researched):** "Grand Theft Auto VI Launch Trailer" (`rz1B4B2yBZY`) and "Grand Theft Auto VI: Pre-Load Now" (`_yl5ELcmugI`): preload is live. Next Wizz Clip: `gta6-rilis` Tue 17 or Wed morning (re-check Rockstar Support + PS Store ID price first).

**Changed on 16 Nov 2026, ~07:45-14:30 (WSL): Wizz Clip `gta6-15hal` POSTED; view counts.**
- User posted `gta6-15hal` at **06:02 WIB** (TikTok analytics; earlier than the planned 11:30-13:00 slot). **On Windows: move `out/wizzclip/news-gta6-15hal.mp4` + `news-gta6-15hal-caption.txt` to `out/wizzclip/uploaded/`** (not present on WSL). Record views at 1 h / 2 h, avg watch, % full; claim nothing (no active GTA campaign yet). `gta6-jelajah` stays unposted (superseded).
- **Views at 16 Nov 14:12 WIB (profile grids):**
  - Wizz Clip (@thewizzclip, 1 follower, 24 likes): `gta6-15hal` 167 (~8 h), Streamchart clip 212, KOF clip 17x (count partly hidden by a popup), both ~1 day old. All far below the 2K claim minimum: nothing to claim yet.
  - Wizz Indonesia (@wizzindonesia, 1,134 followers, 21.8K likes): `cuti` (KASUS #11, pinned) 358.3K, `bsu` 17.6K, `fotogibran` (HOTWIZZ #10, ~19 h) 1,102, `ijazah` 671, `pajak` 666; `saham` and older not readable.
- **`gta6-15hal` analytics 14:22 (~8.3 h):** 167 views, 11 likes, 0 comments, 0 shares, 2 saves, avg watch **10.0 s of 49.95 s (20%)**, **3.23% full**, total play 31m07s, 0 new followers. Views came in one first-hour burst (~130) then stalled: new-account test batch, not pushed further. Read: hook holds ~10 s (same as KASUS bsu 12.6 s), but a 15-item list is too long to finish; try shorter (5-7 items, 25-35 s) for the next news clip.
- Today still: KASUS #16 `phk` 18:00-21:00 (Windows `out/26-phk-short.mp4`), at least 3-4 h after this post and not while it is spiking.

**Changed on 15 Nov 2026, ~21:00-23:30 (Windows): Wizz Clip GTA 6 "15 hal" with Nisa narration; news template gets voice-over; "10 hal" reshot from the Extended Look.**
- **Rockstar "An Extended Look"** (YouTube `tJbzMqJGH4k`, 26:48, PS5 in-game, age-gated) downloaded video-only to `.cache/wizzclip/gta6-trailer/extended.mp4` (232 MB, not in git). Age gate needs a signed-in browser + JS solver: `.venv/Scripts/yt-dlp.exe --js-runtimes node --remote-components ejs:github --cookies-from-browser firefox -f "bv[height<=1080][ext=mp4]" -o ".cache/wizzclip/gta6-trailer/extended.mp4" "https://www.youtube.com/watch?v=tJbzMqJGH4k"` (Chrome cookies fail on Windows: DPAPI; the user runs it with `!`). Contact sheets + checked shot windows in `.cache/wizzclip/gta6-explore/el/` (parachute 1127.5-1138.4, airboat 1030-1032.9, basket 1033-1035.9, dive 1036-1038.4, gym 1038.5-1041.9, jet ski 1045-1046.9, race 1062-1065.9, shooting range 1112-1114.9, motocross 1115-1118.9, robbery 715.5-721.4, police shootout 840-850.4, J&L 1013-1016.9, dusk skyline 1545-1548.4, boat 1573-1576; skip the 1106 livestream (person in a trunk), 1108 bikini beach, club scenes).
- **`gta6-jelajah` (10 hal) re-rendered**: 8 of 11 shots now from the Extended Look (02-04 still trailers; beats 01/07 texts changed to match), 32.2 s, no audio; caption credits "trailer resmi & Extended Look". Superseded for posting by `gta6-15hal` (user's call).
- **New `gta6-15hal` ("15 HAL DI GTA 6") BUILT, not posted:** `out/wizzclip/news-gta6-15hal.mp4` (50.0 s, -14 LUFS, voice only: no music, no sfx), caption `out/wizzclip/news-gta6-15hal-caption.txt` (404 chars, 5 hashtags). Hook "Jangan langsung main misi pas GTA 6 rilis! Coba lima belas hal ini dulu." over the rooftop freefall; 15 items all in Rockstar footage. Topics merged from the user's reference video (T5G "GTA 6 - Everything you need to know", `LEXP66z1pyg`, downloaded 480p to `.cache/wizzclip/gta6-explore/ref/` as reference only: mostly GTA V/RDR2 b-roll and rumours, no footage reused). Nisa (wec) via Cartesia, ~599 credits; clips committed in `tools/wizzclip/news/gta6-15hal/voice/`. Check by ear: "rilis", "nembak", "Tulis" (Whisper small misheard them). Post Mon 16 ~11:30-13:00 WIB instead of `gta6-jelajah` (not Sunday night; check by ear first; wait if the KOF/Streamchart clips are still climbing).
- **Template `tools/wizzclip/news/render.mjs`:** `narration {speaker, say, speed?, tail?}` + per-beat `say` (voiced by the new `voice <id> [--dry-run]` command through `tools/voice/cartesia.py lines`, cache `.cache/wizzclip/voice-cache/`); a voiced beat lasts max(seconds, clip + tail); per-beat `rate` (0.8-1.25, atempo) to fit a shot; `video.win` = clean shot length (warns when a beat crosses a cut); `music: false`; beats limit 18; total window 25-60 s with narration.
- **WSL:** download `extended.mp4` with the command above before re-rendering either GTA video.

**Changed on 15 Nov 2026, ~17:00-21:00 (Windows): HOTWIZZ #10 posted, KASUS #16 built, Wizz Clip news template + 2 GTA 6 videos, week plan.**
- **Week plan Sun 15 - Sat 21 Nov** (Wizz Indonesia + Wizz Clip): `.cache/research/week-2026-11-16/timeline.md` (task list with status), research in `hotwizz.md` and `kasus.md` there (git-ignored, Windows only). Planned: Mon 16 KASUS PHK 18:00-21:00; Tue 17 KASUS pemutihan pajak kendaraan; Wed 18 KASUS bansos 2027 / Perlinsos Digital; Thu 19 HotWizz APEC; Fri 20 KASUS UMP 2027 (Pasal 140; UMP deadline Sat 21 Nov). Breaking slots: Prabowo's 2 VP names (within 2-4 h of submission), Listyo KKEP hearing (1-3 h), BSU "sudah cair" (only on Kemnaker confirmation).
- **Episode 25 `fotogibran` (HOTWIZZ #10) POSTED Sun 15 ~18:50**, `out/uploaded/25-fotogibran-short.mp4`, caption `out/caption/25-fotogibran-caption.txt`. Dedi Mulyadi's reaction to Gibran's photo flipped in the DPRD Jabar Banggar room; ~680 credits. New people photo `assets/shared/people/dedi-mulyadi.jpg` (official 2025 portrait, Pemprov Jabar, public domain; in people.json + README). Custom scene `scenes/kronologi.js` shows the **detik press photo (Bima Bagaskara/detikJabar), not public domain, used at the user's request** with on-screen + caption credit (episode asset `assets/photos/dprd-foto-terbalik.jpg`). Record views at 1 h / 2 h.
- **Episode 26 `phk` (KASUS #16) BUILT, not posted:** `out/26-phk-short.mp4` (64.3 s), caption `out/caption/26-phk-caption.txt`; post Mon 16 18:00-21:00. UU 27/2026 Pasal 228 (7), 229, 230, 294 from the primary text (see `script-short.md`). 874 credits.
- **Beni's Cartesia voice is archived** (bog, `a053f6bc-…` "Andi - Dynamic Presenter": TTS 404 voice_not_found, GET status archived). The only active masculine id-ID Cartesia voice is Galang (= Muklis). In `phk`, Beni's lines were given to Nisa. **`config/speakers.json` bog needs a new voice before any episode uses Beni** (user to choose: a non-id male voice speaking Indonesian, or a clone).
- **Wizz Clip posts:** KOF clip + Streamchart clip POSTED Sun 15 (moved to `out/wizzclip/uploaded/`, new folder for Wizz Clip posts). Claim each via its campaign Google Form after 2K views; keep them up.
- **Wizz Clip news/fact template `tools/wizzclip/news/`** (`render.mjs`, `template/`; usage in the header of `render.mjs`): text-led 9:16 in the brand, beats over muted footage (`video: {src,start,dim,focusX}`), cover card, `"audio": false` = no audio track (user rule: they add the sound in TikTok/YouTube). Beats limit raised to 12. Videos: `gta6-rilis` ("GTA 6 RILIS JAM BERAPA?", `out/wizzclip/news-gta6-rilis.mp4`; post Wed 18 ~19:00 after re-checking Rockstar Support "Last Updated" and the PS Store ID price) and `gta6-jelajah` ("10 hal yang bisa dijelajahi saat GTA 6 rilis", `out/wizzclip/news-gta6-jelajah.mp4`, 32.7 s; Mon 16). Both use the muted official Rockstar trailers in `.cache/wizzclip/gta6-trailer/trailer1.mp4` (QdBZY2fkU-0) and `trailer2.mp4` (VQRLujxTm3c), not in git; research in `.cache/wizzclip/gta6-release/research.md` and `.cache/wizzclip/gta6-explore/research.md` (verified shot windows, dialogue moments, do-not-claim list). Trailer shots are 1-3 s; avoid nightclub/bikini/text-card frames (checked).
- **Wizz Clip caption rule:** at most 5 hashtags per post.
- **WSL:** fetch the two trailers video-only (`yt-dlp -f bv` into `.cache/wizzclip/gta6-trailer/`) before re-rendering the GTA videos.

**Changed on 15 Nov 2026, ~16:00 (Windows): clip tool renamed to Wizz Clip (`tools/wizzclip/`); MotionKlip work moved into the repo; Wizz Clip brand on `cut`.**
- **Rename:** `tools/clip/` is now `tools/wizzclip/` (`wizzclip.py`, `README.md`, `config/`). Scratch moved `.cache/clips/` → `.cache/wizzclip/<slug>/`; finished clips moved `out/clips/` → `out/wizzclip/` (both git-ignored). The old paths no longer exist.
- **MotionKlip work moved into the repo** from `D:\Dev\motionklip\`, which was then deleted. Campaign assets and rules: `tools/wizzclip/campaigns/motionklip/` (`watermark-motionklip.png`, `campaign.json` with CPM, min/max views, exact hashtag order and rules, `windah-streamchart/` with the 2 required Streamcharts images). Tracked clip recipes: `tools/wizzclip/recipes/` (`kof-clip1-orochi-iori.json/.ass`, `windah-streamchart-clip1.json/.ass`), run with `.venv\Scripts\python tools/wizzclip/wizzclip.py recipe <name>`. `recipe` alone lists them; it refuses to overwrite without `--force`. Verified: re-renders match the finished clips exactly (SSIM 1.0).
- **Sources are not in git:** `.cache/wizzclip/kof-windah/source.mp4` and `.cache/wizzclip/windah-streamchart/source.mp4`. The tool prints the exact `fetch` command. The recipes' subtitles need Arial Black and Impact in `.cache/wizzclip/_fonts/` (Microsoft fonts, not committed; copy `ariblk.ttf` and `impact.ttf` from `C:\Windows\Fonts`). Old scripts are kept in `.cache/wizzclip/_legacy-work/`; brand drafts in `.cache/wizzclip/_brand-drafts/`.
- **New Wizz Clip brand** (user; also the video theme). Design canvas (private): https://claude.ai/artifact/EMHZG2k1oLYJrqz5xq6eXz. Mark: two slanted bars "//" (Paper + Volt). Wordmark "wizzclip" in Audex Regular (`tools/wizzclip/fonts/Audex-Regular.ttf`, OFL, `Audex-OFL.txt`, one weight). Labels in JetBrains Mono. Colours: Ink #0E0F12, Graphite #1A1C21, Mist #8C9099, Paper #F4F3EF, Volt #E6FC29 (one accent per screen). Replaces the yellow #FFD21F clapperboard brand. Accounts: TikTok @thewizzclip, YouTube @wizzclipofficial. Goal: gaming and sport news, facts and clips; clips for MotionKlip campaigns when one runs.
- **`wizzclip.py cut` restyled:** Audex captions in Paper with the current word in Volt. Hook = Paper text on an Ink rounded box (`*word*` in `--title` turns Volt) with a short Volt line under it (hard to see over busy HUDs). "SUMBER: @credit" in Mist on an Ink pill at y 1800. Layout, safe zones, timings and -14 LUFS are unchanged; campaign recipes are unaffected. Frames checked: `.cache/wizzclip/windah-nf/brand-hook-1s.png`, `brand-caption-4s.png`.
- **Clip references (user):** the 3 newest videos in `references/` (WhatsApp 15 Nov 15.18.34 PUBG stack + hook box, 15.18.41 GTA SA face/game split, 15.18.47 Streamchart campaign image-led) are the style references for future Wizz Clip clips: inspired, not copied, in our brand (hook = Paper on Ink with one Volt word, 1-2 word seam captions, image-led layout for chart/news, numbered Ink list cards, end on the cover card). `references/` is untracked (Windows only); contact sheets in `.cache/wizzclip/_refs/`.
- **WSL:** pull, then fetch the two sources and copy the two Microsoft fonts before running recipes; rename any local `out/clips/` to `out/wizzclip/`.

**Changed on 14 Nov 2026, ~17:15 (Windows): MotionKlip clipper side project, 2 clips made (not posted). No repo code changed.**
- User joined MotionKlip campaigns (clippers paid per view; Discord `discord.gg/motionklip`, read via Claude in Chrome on Brave). Discord server tag set to **MKLP** (required to claim). Campaign channels added for KOF Legend x Windah, Windah Streamchart, GoPay, Kolaborasi 4 Kage. Rules everywhere: MotionKlip watermark template on every upload, exact hashtag order, footage only from the brief, no AI auto-clippers, no paid views, submitted videos must stay up; claim once per video via the Google Form in each `#…-announcement` / `#claim-reward-…` channel after the min views.
- **KOF x Windah:** CPM Rp 7,000, min 2K, max claim 350K views/video, uploads from 13 Nov; hashtags `#KOFLegend #KingOfFighters #KOFXWINDAH #motionklip #ezklip`; source livestream x2cS00dnpYc (moments: 12:40 three gold, 17:20 Orochi Iori, 43:00/47:00 gacha miss + jackpot, 49:40 full-Orochi boss <10 s; skip 0:00-0:40 politics). **Windah Streamchart:** CPM Rp 10,000, min 2K, max 30K; uploads from 14 Nov; must include the 2 Streamcharts images; hashtags `#windahbasudara #WindahStreamchart #motionklip #ezklip`. **GTA VI category:** budget 0% per clippers; expect a new campaign around GTA 6 launch (19 Nov).
- **Work files lived outside the repo** in `D:\Dev\motionklip\` (source video, watermark, Streamcharts images, `work/render-clip1.sh`, `work/render-clip2.sh`, ASS subtitles, faster-whisper `work/transcribe.py`) (moved into the repo 15 Nov, see above; that folder is deleted). Finished clips + captions were in `out/clips/` (git-ignored; now `out/wizzclip/`): `kof-clip1-orochi-iori.mp4` (36 s), `windah-streamchart-clip1.mp4` (41.8 s). Layout: face cam top, game/chart bottom, subs at the seam, watermark full-frame overlay. Check by ear: KOF clip subtitle at 0:02 "NIH, NIH… NOVA GLOW MERAH!" (from YouTube auto-captions only).
- **Account plan (user, ~17:40):** brand **wizzclip**, one new TikTok + one new YouTube Shorts account, gaming clips from many creators for campaigns. Kept separate from the HotWizz/KASUS account. Advice given: only clip creators with an active campaign or permission, same handle on both, warm up the TikTok account 1-2 days, 1-3 clips/day, real edits (layout/subs/zooms) to avoid "unoriginal"/"reused content" flags.
- To do: user posts on the new wizzclip YouTube + TikTok accounts; ask in campaign chat whether the same clip can be claimed per platform; more KOF clips from the moments above.

**Changed on 14 Nov 2026, ~13:15 (Windows): `ump` (08) and `pahlawan` (15) deleted (user).**
- Never posted and stale (UMP 2027 not announced; pahlawan's hook said "hari ini" for 10 Nov). Deleted on the user's request: Windows `out/08-ump-short.mp4`, `out/15-pahlawan-short.mp4`, captions `out/caption/08-ump.txt`, `15-pahlawan-caption.txt`, and the sources `episodes/08_ump/`, `episodes/15_pahlawan/` (recoverable from git history before this commit). Voice caches `.cache/voice/ump|pahlawan` kept (not selectable for cleanup). `validate --all` 22 ok; `npm test` 102 pass, 1 skipped. **WSL: delete its own `out/` copies of these two if present.** Episode numbers 08 and 15 are now free gaps; keep numbering from the highest (next is 25).
- PHK "batal demi hukum" research not started (user stopped it); stays on the KASUS to-do list.

**Changed on 14 Nov 2026, ~12:50 (Windows): `pajak` POSTED 12:39 WIB; bsu levelling off.**
- **`pajak` posted 12:39** (Studio time); TikTok used the title cover card as the thumbnail. Master moved to `out/uploaded/24-pajak-short.mp4` (Windows). At 12:44: 21 views, 1 like. To do: 1 h / 2 h views (~13:40 / ~14:40), avg watch, % full and **Search vs For You** (tests the search-intent rule a second time); suggested pinned comment "Begitu aturannya terbit, kami update di sini. Gajimu di bawah 10 juta? Tulis di komentar."
- **bsu at 14 Nov 12:36 (~22.5 h):** 14.9K views (+2.5K in 12 h, ~200/h: levelling off), 84 likes, 6 comments, 9 shares, **11 saves** (fastest-growing: people keep it for payout day), avg watch 12.6 s, 2.85% full, 8 new followers (still weak; follow-ask pinned comment advised).
- **Next post** ≥ ~16:00-17:00 and only if pajak is not spiking. Nothing rendered is queued (`out/` has only the unposted `08-ump`, `15-pahlawan`); next is a new build (PHK "batal demi hukum": check pasal numbers on peraturan.bpk.go.id first) or the BSU "sudah cair: cara cek" follow-up when payout starts.

**Changed on 14 Nov 2026, ~01:30 (Windows): `pajak` VOICED and RENDERED (not posted); new Cartesia key; bsu analytics.**
- **New Cartesia key** (user, `.env` 14 Nov 01:09). The pronunciation-dictionary memo of the previous key was moved to `.cache/backup/cartesia-dict-5a855bb8a38137f4d581ad4c.key2.txt`; the pipeline created `pdict_LciFNUJZa3Pi66gniK2S21` under the new key. **If the WSL laptop switches to this key, move its memo in `.cache/voice/chunks/` aside the same way** (otherwise HTTP 404).
- **`pajak` voiced:** 7 lines, ~837 credits. Muklis (`mog`) sounded halting (0.2-0.6 s pauses mid-line, 4.8 syl/s vs Nisa 5.1-6.3), so `tools/voice/tighten.py` was run on `mog` + `bog` (04b567df a053f6bc): 32.5 → 30.0 s, 0 credits. Narration 54.0 s. Hook title re-broken to "GAJI DI BAWAH / RP10 JUTA / BEBAS PAJAK 2027?" (orphan "JUTA" before). Stills 0/5/10/15 s + last frame checked.
- **Master** `out/24-pajak-short.mp4` (Windows only): 55.1 s, 30 fps, -14.0 LUFS, -1.0 dBTP. Caption `out/caption/24-pajak-caption.txt` (684 chars, from `script-short.md`). Backups: `.cache/backup/24-pajak-short.before-tighten.mp4`, `24-pajak-voice-lines-before-tighten/`. Check by ear: "pe pe ha", "pe te ka pe", Airlangga, Ditjen, word starts after the tightened pauses ("Jadi gaji…", "padat karya", "Tulis di komentar"). If Muklis still sounds slow: `mog` `cartesia.speed` 1.08 → ~1.15 and re-voice his 3 lines (~430 credits), then tighten again.
- **Post by Sun 15 Nov** ("Senin lalu" on line 5, "Senin (9/11)" in the caption); not overnight while bsu is on For You; e.g. 14 Nov 11:30-13:00 or evening.
- **bsu at 14 Nov 00:33 (~10.5 h):** 12.4K views, 69 likes, 5 comments, 8 shares, 7 saves, avg watch 12.8 s, 3.02% full, 44% still watching at 5 s, **Search 59.3% / For You 40.6%** (For You up from 8.1%: the algorithm now pushes it beyond search), 5 new followers (weak). Advised a pinned comment "Begitu BSU cair, kami bikin video cara ceknya. Follow biar nggak ketinggalan 🔔".
- **Windows `out/`:** `22-saham` and `23-bsu` moved to `out/uploaded/` (both posted).

**Changed on 13 Nov 2026, ~20:30 (WSL): KASUS #15 `pajak` BUILT, NOT VOICED; bsu spiking.**
- **24 `pajak` (KASUS #15) "Pajak Gaji di Bawah Rp10 Jt"** (from the to-do list). Research/script by an Opus agent (sources S1-S8 incl. PMK 105/2025 in `script-short.md`, caption 684 chars, switch-over note). Verdict: "bebas pajak tahun depan" is only a plan; today PPh 21 is still calculated and borne by the government (DTP, paid in cash) only for padat karya and pariwisata, ending Desember; Menko Airlangga ("Senin lalu") said Ditjen Pajak is still calculating, form not decided; PTKP not rising in January. 7 lines (Nisa/Muklis/Beni, Beni's comment ask on line 3), `cartesia.say` PPh "pe pe ha", PTKP "pe te ka pe". 6 scenes (hook slip, sektor, rencana, ptkp, vonis + cover). `validate pajak` passes. **Not voiced** (Cartesia credits out; ~850 credits, only with the user's go). Then: stills 0/5/10 s + last frame, render, copy master + caption to G:. **"Senin lalu" only holds if it posts by Sun 15 Nov**; otherwise reword line 5 before voicing.
- **bsu at 20:22 (~6 h):** **8,512 views** (2,249 at 17:01, ~+1,900/h), still spiking. Advised: pin it next to kerja, answer comments (no payout date promised), no other post while it climbs, send fresh analytics (watch whether For You rises). Profile: kerja 353.6K, fight 4,328, gibran 2,163, rans 1,691, surat 967, ijazah 651, makzul 230.

**Changed on 13 Nov 2026, ~14:10 (WSL): `bsu` POSTED ~14:05 WIB; KASUS cover shade.**
- **KASUS cover shade (user):** `K.cover` in `src/templates/casefile-kit.js` now darkens the bottom (gradient from y 1440 to ~0.5-0.6 black) so the profile grid's view count is readable; on by default, `shade: false` turns it off. Applies to KASUS renders from now on (posted videos unchanged). `npm test` 103 pass.
- **`bsu` re-rendered** with the shade (57.8 s, -14.0 LUFS, -1.0 dBTP), copy on G: replaced (sizes match), then **posted ~14:05** after saham flattened. News check at 14:00: still no payout date, "belum cair" holds. Master moved to `out/uploaded/23-bsu-short.mp4` (WSL). To do: 1 h / 2 h views, avg watch (target > 10 s; saham 7.2 s), % full.
- **bsu at 17:01 (~3 h):** 2,249 views, 8 likes, 2 shares, avg watch **15.7 s**, **4.75% full**, 66% still watching at 2 s then a slow decline (no cliff); traffic **Search 91.6%**, For You 8.1%; 99% non-followers; age 25-34 39%, 35-44 21%, 18-24 19%; M 50 / F 49. New CLAUDE.md rule "KASUS search intent" from this. Next: BSU follow-up "sudah cair: cara cek" the day payout starts.
- **Cartesia credits ran out (user, 17:15).** Next episodes are built without voice until topped up.
- **saham:** 12:53 667 views, 7.5 s, 2.01%, 1 follower; 14:00 685 (flat), 7.2 s, 1.73%, 12 likes.
- **Profile 14:06:** 1,112 followers, 21.5K likes; kerja 352.4K (pinned), ijazah 640, surat 964, makzul 229. Next post ≥ ~17:00-18:00.

**Changed on 13 Nov 2026, ~12:00 (WSL): KASUS #14 `bsu` BUILT, VOICED and RENDERED (not posted); saham numbers; Cartesia `say` bug found.**
- **23 `bsu` (KASUS #14) "BSU Rp900 Ribu: Kamu Dapat?"**, first episode under the KASUS shape rule. Research/script by an Opus agent (Permenaker 16/2026 full text read on JDIH Kemnaker; sources S1-S11, Jangan dipakai, Belum pasti in `script-short.md`). Verdict: rule in force since 28 Okt, money **not paid** (Menaker 9 Nov: "masih di Kementerian Keuangan"; plan Nov-Des, no date; bsu.kemnaker.go.id status check "akan diumumkan" on 13 Nov). No payment channel, bank or app names on screen (Kantor Pos only a plan). 6 scenes by a Sonnet agent (hook slip Rp900.000 + BELUM CAIR stamp, syarat checklist + Beni's KAMU MASUK? YA/TIDAK at ~20.6 s, patokan, status timeline, waspada, vonis + cover "BSU RP900 RIBU / KAMU DAPAT?" with a large slip). Fixed after stills: stamp moved off the amount and inside x ≤ 960; syarat strike + source line hidden when Beni's card shows.
- **Voice:** Cartesia, 7 lines, ~825 credits, narration 56.7 s. Check by ear: BSU, BPJS Ketenagakerjaan, UMK, HRD, "tiga koma lima juta", "memperbaikinya".
- **Master** `out/23-bsu-short.mp4` (WSL; copied to the user's `G:\Other computers\My Laptop\out\`): 57.8 s, 30 fps, -14.0 LUFS, -1.0 dBTP. Caption `out/caption/23-bsu-caption.txt` (694 chars; also on G:). **Before posting:** re-check the news (if paid, the verdict is wrong); after Sun 15 Nov "Pekan ini" (status line, ~107 credits) and the "STATUS 13 NOV" chip go stale. Post once saham flattens.
- **Bug (not fixed, voice code):** for Cartesia, the top-level `say` map in `narration.json` is ignored: `src/pipeline/voice.mjs` passes `n.say` only for Supertonic; Cartesia reads `cartesia.say`. So saham's IHSG/BEI and ijazah's BPKB/PHK respellings were never applied. `bsu` puts its map under `cartesia.say`. A fix needs `npm test` (and a version bump only if the user asks).
- **New rule (CLAUDE.md):** on WSL, every render's master and caption are also copied to `G:\Other computers\My Laptop\out\` (+ `caption\`) via `powershell.exe Copy-Item`; check first, ask before overwriting.
- **saham at 11:48 (4.3 h):** 480 views, 7 likes, 1 share, 2 saves, avg watch 6.8 s, 1.85% full (09:04: 63 views, 9.9 s, 2.94%). Wider batch leaves at ~7 s: topic too narrow, as the KASUS shape rule says.

**Changed on 13 Nov 2026, ~09:30 (WSL): `saham` POSTED 07:33 WIB; KASUS script-shape rule.**
- **`saham` posted 07:33** (Studio time; user said ~07:00). At 09:04 (~1.5 h): 63 views, 3 likes, 1 share, 1 save, 0 comments, avg watch 9.9 s of 61.6 s, 2.94% full, 0 new followers. Drop around ~10 s, where the hook hands over to the `total` line (83 + 300 = 383 bookkeeping). Retention graph and For You % not yet seen. TikTok picked the hook frame (with burned caption) as the cover; advised switching to the last frame via Edit post if offered. **Move `out/22-saham-short.mp4` to `out/uploaded/` on Windows** (the master is not on WSL).
- **Profile at 08:34:** kerja 351.6K (pinned), ijazah 473 (from 63 at 22:04: recovering, no shadowban), surat 959, makzul 225, fight 4,318, gibran 2,159, rans 1,679, diskon 451.
- **New rule "KASUS shape"** (CLAUDE.md content rules, README "KASUS casefile look", checklist "Retensi" in the `--format kasus` script template + golden fixture): topic that changes something for an ordinary viewer; hook with "kamu"; line 2 = what it means for the viewer (background/bookkeeping/procedure later or on screen); comment question by ~20 s; 45–60 s, 6–7 lines. Tests `cli` + `casefile` pass.
- Next post ≥ ~11:00 and not while saham/ijazah are climbing.
- **KASUS to-do list (user picked 13 Nov, from an Opus research pass; sources still need a full check):**
  1. **BSU Rp900 ribu: kamu termasuk yang dapat?** Permenaker 16/2026 (28 Oct): Rp300 rb × Oct–Dec paid as Rp900 rb in Nov–Dec via Himbara/Pos; gaji ≤ Rp3,5 juta or UMK if higher; aktif BPJS TK; no ASN/TNI/Polri; bsu.kemnaker.go.id only (scam links). Katadata 1 Nov, Okezone 4 Nov, Bisnis. Stale after Dec.
  2. **Gaji di bawah Rp10 juta bebas pajak tahun depan?** Partly true: Airlangga 9 Nov, PPh 21 DTP for all sectors < Rp10 juta (~7,54 juta workers; IKPI, DDTC, Investortrust); DJP "masih dikaji"; 2026 basis PMK 105/2025 covers labour-intensive + tourism only; PTKP not rising in Jan 2027. Say "rencana"; tax disclaimer. Follow-up when the PMK is out.
  3. **Di-PHK tanpa kesepakatan? Kini batal demi hukum.** UU 27/2026 Pasal 228 ayat (7) (batal demi hukum, wajib dipekerjakan kembali) and Pasal 230 (10 banned PHK reasons) per CNBC 9 Nov, Fortune IDN; **check the pasal numbers on peraturan.bpk.go.id**. Rehire is not automatic (PHI route); bukan nasihat hukum.
  - Also researched, not picked: tiket Nataru PPN DTP (PMK 77/2026), PPh 22 0,5% online sellers, pemutihan pajak kendaraan (Jakarta to 31 Dec), PBI BPJS nonaktif, transfer-bank tax hoax, MUI vape fatwa 131/2026, UMP 2027 (hold until announced).

**Changed on 12 Nov 2026, ~22:30 (Windows): new TikTok profile picture; reach check; `saham` moved to Friday morning.**
- **Profile picture:** the user picked option A (Nisa centre, Muklis left, Beni right, heads over a teal ring on paper, red KASUS stamp) and has set it on TikTok. Saved as `assets/shared/brand/profile-kasus-teal-ring.png` / `.svg`; generator `tools/profile-picture.cjs <outDir>` (also builds the unused options B teal ground and C case folder).
- **Reach:** at 22:04 ijazah had 63 views ~6 h after posting (~16:00); surat 934, makzul 225 (both flat). The user feared a shadowban; TikTok Studio "Account check" says "No outstanding issues" and System notifications have no violation. Read as a weak first batch (16:00 weekday slot, narrower topic than cuti), not a restriction. Ask for ijazah's traffic source (For You %) and retention.
- **saham NOT posted yet:** post Fri 13 Nov ~06:30-07:30, before market open (hook "mulai Jumat ini" still true). Then log 1 h / 2 h views and move it to `out/uploaded/`.

**Changed on 12 Nov 2026, ~17:30 (Windows): KASUS #13 `saham` BUILT, VOICED and RENDERED (not posted); new caption rule.**
- **22 `saham` (KASUS #13) "300 Saham Tak Dihitung IHSG"**, hook 1 picked by the user ("Tiga ratus saham, mulai Jumat ini tidak lagi dihitung di IHSG. Kata BEI, ini bukan delisting."). Scaffolded with `new saham --format kasus --number 22`; 6 custom casefile scenes: hook (300-dot board goes hollow on "dihitung", DELISTING struck + stamp BUKAN DELISTING / KATA BEI), total (bar 83 + 300 = 383), kenapa (Beni's question, ten holders, donut to 92,5%), arti (three ticks + BEI disclaimer quote), dampak (100-box grid ~6%, divisor chip, two analyst views, then comment card PERLU NGGAK?), vonis (folder, KASUS DITUTUP, BUKAN SARAN INVESTASI; cover "300 SAHAM / TAK DIHITUNG / IHSG" with a large IHSG board). Fresh check ~16:45 (Kompas, Kontan, Bareksa, investor.id) still "mulai Jumat 13 Nov, bukan delisting". Sources S1-S8 and do-not-use in `script-short.md`; no company names/tickers. Say map IHSG "i ha es ge", BEI "be e i".
- **Voice:** Cartesia, 8 lines, 854 chars (~854 credits), narration 60.6 s. Check by ear: "i ha es ge", "be e i", "sembilan puluh dua koma lima", "delisting".
- **Master** `out/22-saham-short.mp4` (Windows only): 61.6 s, 30 fps, -14.0 LUFS, -0.9 dBTP (0.1 over target). Stills checked at 0/5/6.5/10 s, every scene and the last frame. Caption `out/caption/22-saham-caption.txt` (593 chars). **Post tonight ~19:30-21:00 (≥3-4 h after ijazah) and before Friday's market open.**
- **New rule (CLAUDE.md content rules): captions at most 700 characters**, emoji and hashtags included; short sources line.

**Changed on 12 Nov 2026, ~16:30 (Windows): `ijazah` (KASUS #12) POSTED; `surat` views logged; stocks KASUS still waiting on the user's hook pick.**
- **`ijazah` posted ~16:00 WIB** (user: "done upload ijazah"), >3 h after surat (~12:40) and surat had flattened. Master moved to `out/uploaded/21-ijazah-short.mp4` (Windows only; surat too). Next post ≥3-4 h later (~19:30+). Still to do: record its views at 1 h and 2 h plus watch time and % full; ear check of "BPKB", "PHK", "Pasal tujuh puluh delapan" (and "Muzani", "Projo", "Budi Arie" for surat) by the user.
- **`surat` views:** 0 at 12:43, 839 at 15:13, 882 shortly after (flat, ~+43). Profile 15:13: kerja 345.9K (still the pinned tile), krl 3,770, fight 4,130, gibran 2,081, rans 1,664, makzul 222. KASUS reaches far more than HotWizz news. Watch time and % full not yet recorded; pin decision stays with the user (kerja stays pinned).
- **Open (time-critical):** KASUS #13 "300 saham keluar dari IHSG 13 Nov" (HSC rule): research is in the entry below; needs the user's hook pick (1, 2 or 3), a build go and a Cartesia go (~1,000 credits). Fetch `origin` for the next free episode number first (surat 20, ijazah 21 so far).

**Changed on 12 Nov 2026, ~12:50 (Windows): `surat` FINAL, RENDERED and POSTED (~12:40 WIB); pension scene added; KASUS lead researched (not built).**
- **`surat` (HOTWIZZ #09) posted ~12:40 WIB**, before the 14:00 paripurna. Final master `out/20-surat-short.mp4` (Windows only): 66.6 s, 30 fps, -14.0 LUFS, -1.0 dBTP, 6 scenes: hook (user's CNBC Indonesia photo of Gibran at Gedung Nusantara III, cropped 520×366 to `assets/shared/people/gibran-mpr-cnbc.jpg`, **not public domain, credit "Foto: CNBC Indonesia" in the caption**, listed in the people README only), status, paripurna (HMP announcement 14:00 "dijadwalkan"), mundur, **pensiun**, penutup. Cover = last frame: "*SURAT MUNDUR* / GIBRAN / SUDAH SAMPAI / MPR?", chip KATA KETUA MPR, official portrait (the cover fit wraps a short longest line, so the 4-line title is the one that checked out). First/last frame PSNR 49 dB. Hook line: "Ketua MPR Ahmad Muzani menyatakan Gibran telah menyampaikan surat pengunduran diri…" (Muzani on the record after the 11:20 meeting: detik, Republika, CNN, Kompas; later kumparan "MPR Terima Surat…", Antara "MPR tindak lanjuti"; Muzani said he had not yet opened it; pimpinan MPR rapat, then rapat gabungan; MPR has ≤60 days, the President 14 days to name two). Caption `out/caption/20-surat-caption.txt` (1,154 chars, Haiku; "Bukan nasihat hukum", CNBC + Kemensetneg credits). Backups in `.cache/backup/` (Variant A, before-pensiun, `20-surat-short.before-pensiun.mp4`, old dictionary memo). Cartesia total ≈ 714 + 486 + 272 credits on the new key.
- **New scene `pensiun` (custom `scenes/pensiun.js`, step 5 of 6)**: the user asked for resign vs impeachment benefits; their premise ("impeached = no pension/house/car") was **half right**. UU 7/1978 Pasal 6 (pensiun 100% gaji pokok) and Pasal 8 (rumah + kendaraan negara dengan pengemudi) apply to a Wapres who "berhenti dengan hormat"; Penjelasan Pasal 6: every dismissal is "dengan hormat, kecuali apabila MPR … secara tegas menyatakan … tidak dengan hormat". Law never mentions "mengundurkan diri" or "pemakzulan"; term length does not affect the pension; no amendment found (still "Berlaku"). Outlets: Suara 11 Nov ("tidak otomatis berbeda"), CNBC Indonesia and detikFinance 12 Nov, Mahfud (Warta Ekonomi 12 Nov: "mundur atau dimundurkan haknya sama saja"); Warta Ekonomi 10 Nov "dimakzulkan: tidak ada fasilitas" contradicts the text (not used). Caveat: the "ketetapan MPR" wording is from 1978 and untested under UUD Pasal 7A/7B. Screen: MUNDUR vs DIMAKZULKAN, three dim rows lit on "dapat/rumah/mobil", right column's ticks turn red asterisks and the "KECUALI MPR TEGAS NYATAKAN "TIDAK DENGAN HORMAT"" card draws on "gugur". Sources L2/L3/S16 in `script-short.md`. Narration now 65.6 s (over the 60 s guideline; the user posted as is). Check by ear: "tahun seribu sembilan ratus tujuh puluh delapan".
- **Numbers (12 Nov 12:43):** kerja 345.4K (pinned), **surat 0 (just posted, shown as the 2nd tile)**, makzul 221 (no longer pinned), fight 4,066, krl 3,770, gibran 2,040, rans 1,656, hapus 5,043, diskon 439. Still to do: record surat's views at 1 h and 2 h plus watch time and % full; the user decides whether to pin surat. `ijazah` should go up ≥3–4 h after surat (~19:00 or 13 Nov lunchtime).
- **NEXT KASUS lead (researched by an Opus agent, NOT built; next free episode number must be checked on `origin` first): "300 saham keluar dari IHSG 13 Nov".** Correct wording: from Fri 13 Nov BEI stops counting **300 additional stocks in the IHSG calculation**; they are on the HSC list (kepemilikan saham terkonsentrasi tinggi), which grows 83 → **383** (the first 83 left on 2 Nov). **Not delisting, not suspension/UMA, not the MSCI rebalance (effective 30 Nov after close).** HSC criterion (Komite HSC 10 Nov): ≤10 scripless holders plus scrip holdings, cumulatively ≥92,5%, ownership data as of 30 Oct; Rp5 T market-cap screen and PIR dropped. BEI: the 300 are ~6,16% of IHSG market cap, divisor adjusted; "Bukan delisting, tetapi tidak diperhitungkan di dalam perhitungan IHSG" (Jeffrey Hendrik, Dirut BEI). Notices BEI Peng-00201/BEI.POP/10-2026 (2 Nov effect) and Peng-HSC-00088/BEI.WAS/11-2026 + KSEI Peng-00032/PWS/KSEI/1126 (11 Nov) are known only **second-hand** (idx.co.id returned 403; no POJK/pasal found); outlets: Liputan6 10 Nov, Kompas 11 Nov ×2, kumparan 11 Nov 19:47, CNBC Indonesia 11 Nov 20:15, Infobanknews 11 Nov (OJK: "banyak masukan"), CNN Indonesia 12 Nov 07:50, investor.id 12 Nov 11:47. Analysts disagree on the effect (prices not automatic, possible defensive selling, MSCI reading). Do not use: company names/tickers, "delisting/didepak/dihapus", LQ45/IDX80/KOMPAS100 claims, Kiwoom 6,08% and "-16 poin", "~40% emiten", index-fund claim. Hook options: "Tiga ratus saham. Mulai Jumat, tak lagi dihitung di IHSG." / "Kata BEI: 300 saham tambahan dikeluarkan dari perhitungan IHSG, tapi bukan delisting." / "383 saham kini di luar IHSG. Sahamnya masih bisa dibeli. Kok bisa?". Shape: hook, what changes, why (10 pihak/92,5%), what it does not mean (BEI disclaimer: "tidak serta merta menunjukkan adanya pelanggaran"), how a stock gets back in, verdict + comment question; "Bukan saran investasi". Time-critical: post 12 Nov or 13 Nov morning. Waiting for the user's hook pick and go (~1,000 Cartesia credits).

**Changed on 12 Nov 2026, ~11:00 (Windows): `ijazah` cover fixed and re-rendered; `surat` rewritten and VOICED; new Cartesia key.** (Superseded by the entry above for `surat`.)
- **`ijazah` (KASUS #12) re-rendered** with a large IJAZAH document on the cover (rule 10): generic sheet "DOKUMEN ASLI", teal seal, no name/number. `K.cover` in `src/templates/casefile-kit.js` got an optional `art` slot (raw HTML under the tag, replaces the icon; backward-compatible); `episodes/21_ijazah/scenes/vonis.js` uses it. Master `out/21-ijazah-short.mp4` (Windows only): 83.3 s, 30 fps, -14.0 LUFS, -0.9 dBTP (0.1 over the target, as before); last frame checked. Old master `.cache/backup/21-ijazah-short.before-cover.mp4`. No voice credits. `npm test`: 101 pass, 1 flaky (`lock.test.mjs` "breaker never removes a re-created lock" failed once in the full run, 3/3 alone), 1 skipped. Still to post: ≥3–4 h after #09, e.g. ~19:00. Not yet checked by ear: "BPKB", "PHK", "Pasal tujuh puluh delapan".
- **`surat` (HOTWIZZ #09) rewritten per the #08 lesson:** 5 scenes (hook, status, paripurna, mundur, penutup), ~714 chars, 49.7 s narration. Cover "*SURAT MUNDUR* / GIBRAN / KE MPR HARI INI?", chip KATA KOMISI III DPR, Gibran photo. Variant A backed up in `.cache/backup/20-surat-{narration,episode}.variantA.json` (Windows only). `script-short.md` has the new table, switch-over lines (MPR confirms receipt = B-2 / handed over but not announced / denial), sources S8–S11 and new do-not-use items.
- **News check 12 Nov (09:15 and ~10:30 WIB), all opened and quoted in `script-short.md`:** Bambang Pacul: "pimpinan MPR standby", no time given (Liputan6 07:59, Merdeka 08:21; Kompas 10:28 says he did not directly confirm Gibran's visit); Muzani Wed night "Saya belum dengar, saya belum lihat" (Suara, IDN Times); Setjen MPR still without confirmation from Setwapres; DPR paripurna moved 10:00 → 14:00 by DPR letter (Kompas, Suara, IDN Times); Habiburokhman (Ketua Komisi III) at the Kapolri raker: "Jam 11 Gibran menyerahkan pengunduran diri" (Antara 09:50, Kompas 10:05, Suara 10:15, Suara Surabaya; no source named, "katanya" in some); MPR leaders arrived at parliament ~10:00 (Antara 10:21, Kompas 10:28). Still no Istana/Setwapres/Mensesneg/Gibran statement. "10.00" handover time not used.
- **Voiced at ~10:50:** hook now "Ketua Komisi III DPR Habiburokhman menyebut Gibran akan menyerahkan surat pengunduran diri ke MPR siang ini, dan pimpinan MPR sudah berdatangan ke parlemen." (~714 Cartesia credits, new key.) Hook stamp set to BELUM RESMI (the longer BELUM DIKONFIRMASI overflowed the right edge). **Stills 0/5/10 s looked right except that stamp; the last frame is not captured yet** (stills `--at` rejected 50.3/50.8/51.5; probe ~49.0–49.6). Check by ear: "Habiburokhman", "Komisi III", "Muzani".
- **User stopped the 10:30 job: "Gibran will be on dpr at 11, so run check again on 12.00 before changes."** A one-shot re-check was scheduled for ~12:00 (session-only cron): it reports first, edits only if the facts clearly change the hook, re-voices only changed lines. If the MPR received the letter, use B-2 (hook + status, maybe paripurna), cover DITERIMA MPR / KATA MPR. Post before the 14:00 paripurna if "siang ini" is kept; otherwise rewrite `paripurna` to what it did.
- **New Cartesia key:** the old pronunciation-dictionary id memo in `.cache/voice/chunks/` pointed at the old account (HTTP 404 "pronunciation dictionary not found"). Moved to `.cache/backup/cartesia-dict-5a855bb8a38137f4d581ad4c.oldkey.txt`; the pipeline re-created the dictionary under the new key (no audio caches touched). If the other laptop also switches keys, do the same.
- **Numbers (12 Nov 09:25):** kerja 344.6K, hapus 5,040, fight 4,050, krl 3,770, gibran 2,034, rans 1,641, emas 862, diskon 435, **makzul 210** (104 at 2 h; stalled: procedure explainer, and a text-only cover while the two Gibran-face covers pulled views; rule 10 confirmed). Advice: swap makzul's pin for surat once posted; keep kerja and fight pinned.
- **Routing note:** read `ai-routing.md`: new claims = Opus high; one scene's art = Sonnet medium (ijazah cover done on Sonnet 5.5); captions of already-sourced facts = Haiku.
- **Also today:** Komisi III–Kapolri raker on the wiretapping case (12 Nov, closed early for the Gibran news); research after it if a topic is wanted.

**Changed on 11 Nov 2026, ~22:00 (Windows): content rules in CLAUDE.md; subject photo on every cover; #08 analytics.**
- **#08 `makzul` at ~2 h (21:20):** 104 views, 4 likes, 0 comments/shares/saves, average watch 17.8 s of 64.8 s, 5.3% full. The drop is around the start of "Begini alurnya" (~15–17 s): news viewers leave at a procedure explainer. Advised: pin #08, add the Projo update line to the caption, no re-upload.
- **New user rule: subject photo on the cover.** README retention rule 10. HotWizz uses the named person via `hw-cover` `cover.person`; KASUS shows the subject object large. A text-only cover needs a reason. Applied to #09 `surat` (cover now has `people/gibran.jpg` and the Kemensetneg credit; `validate surat` ok).
- **`CLAUDE.md` now has a "Content rules" section** (sources, wording, hook, length/shape, cover, voice, look, posting) pointing to the README; the voice-code paragraph moved under its own heading.
- **#09 plan for the morning (user chose to wait):** besides picking A/B-1/B-2, tighten the script per the #08 lesson: 4–5 lines (~35–40 s); cut the MPR/HMP process to one line or an on-screen pointer to #08; move the comment question to the middle.
- ~~Open: `ijazah`'s cover was title-only~~ Done 12 Nov: large IJAZAH document on the cover, re-rendered (see the 12 Nov entry).

**Changed on 11 Nov 2026, late night (Windows): KASUS #12 `ijazah` RENDERED (not posted); `new --format kasus` now uses the casefile look.**
- **Topic pick (fresh trend search):** UU 27/2026 sequel to kerja. Other candidates noted: "transfer bank kena pajak 9 Nov" hoax (Antara/DJP: not true; real item is PPh 22 0,5% for online sellers, exempt ≤ Rp500 juta; going stale), "Pertalite naik Januari?" (Bahlil: subsidised BBM/LPG 3 kg unchanged to 31 Dec; keekonomian > Rp20.000; revisit mid/late Dec).
- **Format (Sonnet agent):** `config/formats/kasus/` now scaffolds theme `casefile` with `F1.casefile` scenes (hook/fakta/sisi/vonis, K.cover title card). New `tests/casefile.test.mjs` (runtime.look validation, kit loaded only with a look, caption style, scaffold markup/safe areas), kasus golden `tests/fixtures/scaffold/kasus/`, `cli`/`schema` tests updated, README "KASUS casefile look" section. `runtime-helpers` test now allows `look` (it failed once an episode with the casefile theme existed). `npm test` 102 pass, 1 skipped.
- **21 `ijazah` (KASUS #12) "Ijazah Ditahan Kantor? Kini Dilarang UU":** research by an Opus agent from the UU 27/2026 PDF (peraturan.bpk.go.id Details/359755; LN 2026/179, berlaku 28 Okt 2026) and PP 35/2021; quotes spot-checked (Pasal 78 (1)-(2), 79 (2), 237, 253 (3)-(4)). Facts: ban on requiring/holding ijazah or original personal documents "sebagai jaminan" (Penjelasan: paspor, akta, buku nikah, BPKB…), one exception (training paid by the employer under a written PK), administrative sanctions that don't cancel the duty to return; pesangon ladder unchanged 1–9 bulan (Pasal 232), but pailit / tutup rugi 2 tahun / kahar / PKPU / SP now 1× instead of 0,5× (Pasal 237, 239, 240, 244); dana cadangan pesangon wajib (Pasal 253), lembaga pemerintah, UMK exempt, sanction up to licence revocation, PP by 28 Okt 2027 (Pasal 312). Title changed from "Sekarang Dilarang": SE Menaker M/5/HK.04.00/V/2025 already banned it (non-binding). No transition rule for ijazah held before; not claimed. Do-not-use and sources in `script-short.md`.
- 6 scenes (hook, ijazah, pesangon, cadangan, cek, vonis) built by a Sonnet agent; three layout bugs from the first stills fixed (hook pen ring/"SEBAGAI JAMINAN" past x 960, cadangan tile overlap, cover orphan "UU"). Cover: "IJAZAH DITAHAN / KANTOR? / KINI DILARANG UU" (teal last line).
- **Voice:** Cartesia, 9 lines (Nisa, Muklis, Beni asks), 1,206 credits, narration 82.2 s. Check by ear: "BPKB", "PHK", "Pasal tujuh puluh delapan".
- **Master** `out/21-ijazah-short.mp4` (Windows only): 83.3 s, 30 fps, -14.0 LUFS, -0.9 dBTP (0.1 over target), lint 0 errors. Caption `out/caption/21-ijazah-caption.txt` (Haiku). **Post ≥3–4 h away from #09**, e.g. 12 Nov ~19:00 or 13 Nov lunchtime.

**Changed on 11 Nov 2026, ~21:30 (Windows): `makzul` POSTED ~19:20 WIB; HOTWIZZ #09 `surat` scripted, NOT voiced.**
- **`makzul` posted** from the WSL master (64.8 s; Windows `out/` was replaced with the WSL copy and checked: status card "120 anggota · 8 fraksi", frame 0 = cover). Moved to `out/uploaded/19-makzul-short.mp4` here. TikTok chose a hook frame as the cover (B&W Gibran + title, burned caption at the bottom); advised picking a frame before the caption appears, pinning #08 as the third pin, and adding a caption line about the Projo claim (below). Do not delete it: everything on it is still true.
- **Numbers (11 Nov 19:26):** kerja 336.5K, hapus 5,026, fight 4,000, krl 3,755, gibran 2,017, rans 1,627, emas 858, diskon 418, makzul 0 (just posted).
- **Posting advice given:** 1–2 posts a day (max 3 on a breaking day), ≥3–4 h apart, never while another video is spiking (diskon vs kerja); HotWizz as soon as ready (freshness matters most: ~20 h-old stories got 1.6–5K, fresh ones 2–4K, the huge ones 250K+); KASUS at 18:00–21:00 or 11:30–13:00 WIB (general Indonesian peaks, not the account's data). Ask the user for TikTok Studio → Followers → most active times.
- **News 11 Nov evening:** Ketum Projo Budi Arie says Gibran resigned and handed his letter to Prabowo at Lanud Halim ("Betul"; kumparan 19:16, Viva, Suara 19:05/19:37, Republika 19:16, IDN Times). No official confirmation or denial from Istana, Setwapres, Mensesneg, MPR or Gibran as of ~21:00 (Republika, Suara, Katadata asked). Letter to MPR on Thursday is "dikabarkan" (Katadata, unnamed sources); no outlet that opened gives a 10:00 time for it or for the paripurna. IDN Times-only: Istana Wapres press conference cancelled. Pedoman 20:32 "Gibran Resmi Mundur" rests only on Budi Arie (do not use). Correction: Bambang Pacul's "belum ada" was about the DPR's HMP letter, not a resignation letter.
- **20 `surat` (HOTWIZZ #09) "Gibran Serahkan Surat Mundur?"** scaffolded with `new surat --flash --number 20`; research, script and manifest by an Opus agent (ai-routing: new claims). `validate surat` ok, 6 scenes: hook (hw-hook, B&W Gibran, `introCover`, stamp BELUM RESMI on "Halim"), status (hw-resmi), besok (hw-split MPR vs DPR, Kamis 12 Nov), mundur (hw-art dokumen, Pasal 8 ayat 2, MAKS 60 HARI), hmp (hw-art dpr, HMP TETAP JALAN), penutup (hw-cover "*SURAT MUNDUR* / GIBRAN / SUDAH ADA?", chip KATA PROJO, no face). Variant A (tonight's state) is in `narration.json`: 6 lines, 803 chars. `script-short.md` holds Variant B-1 (Istana confirms: re-voice hook + status only, cover DIKONFIRMASI / KATA ISTANA), B-2 (MPR received it: 4 lines), a denial hook (ISTANA MEMBANTAH), sources S1–S7, Do not use, and a caption draft.
- **Next (12 Nov ~08:30, user chose to wait):** pull, news check, pick A/B-1/B-2/denial, update lines + cover chip, `voice surat` (~800 Cartesia credits), stills 0/5/10 s + last frame, render, final caption (Haiku), post before or right after the 10:00 events. Also the Komisi III–Kapolri raker on the wiretapping case is 12 Nov.

**Changed on 11 Nov 2026, late evening (WSL): `makzul` status updated for the formal HMP, re-rendered (not posted).**
- **News (11 Nov midday):** 120 DPR members from 8 factions (PKS 28, NasDem 19, PKB 18, Demokrat 18, PDIP 14, Golkar 11, Gerindra 11, PAN 1) formally handed the HMP to pimpinan (Saan Mustopa, Cucun); to be read at the paripurna on Thu 12 Nov (CNN, detik, kumparan, CNBC, Antara, Republika). Still no resignation letter (Doli Kurnia: DPR doesn't know if one exists; the viral "letter to DPR" video is a hoax per Jalahoaks). No Gibran/Setwapres response to the HMP. Komisi III–Kapolri raker on the wiretapping case is still set for 12 Nov. Unverified, not used: Suara headline that HNW gave up his MPR leadership seat.
- **`status-0` re-voiced** (Cartesia, 149 credits): "Rabu siang, seratus dua puluh anggota DPR dari delapan fraksi resmi mengajukan hak menyatakan pendapat. Surat pengunduran diri Gibran belum diterima." Status cards: 120 anggota · 8 fraksi / HMP ke paripurna Kamis / surat belum diterima. New source S6 in `script-short.md`.
- **Master** `out/19-makzul-short.mp4` (WSL): 64.8 s, 30 fps, -14.0 LUFS, -1.0 dBTP. Caption rewritten at `out/caption/19-makzul-caption.txt` (WSL). **The Windows master and caption are stale: post the WSL version.** Check by ear: "seratus dua puluh", "hak menyatakan pendapat".
- **#09 trigger:** what the 12 Nov paripurna does with the HMP (read out, Bamus, vote), or a resignation letter.

**Changed on 11 Nov 2026, night (Windows): Wizz Clip channel assets and clip-tool rebrand.**
- **News check (11 Nov):** still no Gibran resignation letter to the MPR and no HMP filed; #08 `makzul` is accurate as rendered. New angles, not built (user said "not yet"): Gibran plans PK at MA or PTUN, Yusril says he has no standing for PK; if he resigns, Prabowo sends 2 names to the MPR. Komisi III raker with Kapolri Suyudi on the wiretapping case is 12 Nov: research after it.
- **Channel assets (Windows `out/design/` only, not in git):** `wizz-clip-banner-2560x1440.png` (logo centred on black with a soft glow, yellow clapper bars at the edges outside the phone safe area; user removed the tagline and the background stripe texture), `wizz-clip-banner-guide.png` (same with the 1546×423 safe area marked; do not upload), `wizz-clip-watermark.png` (600×600 transparent clapperboard icon with a dark shadow, for YouTube Customization → Branding → Video watermark). Built from the user's `Downloads\wizzclip.png`; the old brand-canvas artifact link no longer opens. Channel setup steps given (avatar `Downloads\Wizz_Clip_Logo_800x800_HD.png`, banner, watermark, bilingual description, settings); user has not confirmed they are done.
- **`tools/clip/wizzclip.py` rebrand:** hook title is now a slanted brand-yellow (`#FFD21F`) bar with near-black italic text; caption current word in brand yellow; "SUMBER: @credit" in a near-black pill at y 1800 with the label in yellow; the burned-in "WIZZ CLIP" text is removed (the YouTube watermark replaces it). Tested on `windah-nf` (frame checked, test clip deleted). README updated.
- **Channel description (user asked for a general one, not GTA-specific):** "Momen terbaik dari kreator dan streamer favoritmu, dipotong singkat dengan subtitle Indonesia. 🎬 / Lucu, seru, heboh: semua dalam satu Shorts. / Klip dibuat dengan izin kreator dan kredit selalu dicantumkan. / Untuk kerja sama atau permintaan penghapusan, hubungi email di bawah." plus an English paragraph; keywords `wizz clip, klip streamer, klip kreator, shorts indonesia, momen lucu, gaming`. Needs a contact email in Basic info.
- **Advice given:** clipping without permission risks copyright strikes (3 = channel gone) and Content ID claims (revenue goes to the owner), and YPP review may reject a clips-only channel as "reused content". Order: campaign streamers first; otherwise only streamers who publicly allow clipping (keep a screenshot); always add subtitles/hook; if any clip lacks permission, change "dengan izin kreator" in the description. Explained CPM vs RPM: Shorts RPM is low (pooled ads, 45% share), visible only after YPP in Studio → Analytics → Revenue; campaign "CPM" is the platform's fixed pay per 1K views on top of YouTube, usually worth more.

**Changed on 11 Nov 2026, evening (Windows): HOTWIZZ #08 `makzul` built and RENDERED (not posted).**
- **19 `makzul` "Gibran: Mundur atau Dimakzulkan?"** explains the impeachment process next to the resignation route. The user asked for "good visualisation" of impeachment. 5 scenes:
  - hook: hw-hook with `introCover`, Gibran photo.
  - status: hw-resmi. Puan will process it; Bamus not met yet; no resignation letter received.
  - **alur:** custom wrapped `scenes/alur.js`. A 4-station route visible from frame 0: USUL HMP ≥25 (dots), PARIPURNA DPR 2/3·2/3 (seat arc), MK ≤90 HARI (day counter + TERBUKTI? → DITERUSKAN stamp), MPR 3/4·2/3 (seat arc + "WAPRES BOLEH MEMBELA DIRI"). A red marker travels between stations on the cue words Pertama / paripurna / Mahkamah / terbukti / Terakhir.
  - **mundur:** custom `scenes/mundur.js`. The impeachment route dimmed (4 TAHAP) vs the resignation track (1 SIDANG MPR): kursi kosong → MPR pilih dari 2 calon usulan Presiden → ≤ 60 HARI stamp.
  - penutup: hw-cover, no person; cover "MUNDUR ATAU DIMAKZULKAN?", chip MUNDUR VS MAKZUL.
- **Sources** (`episodes/19_makzul/script-short.md`): law checked against the UUD 1945 one-text PDF (Pasal 7A, 7B ayat 1, 3-7, Pasal 8 ayat 2) and UU 17/2014 Pasal 210-211. News S1-S5 from CNN, Kompas, Tirto, TribunWow, NU Online, BangsaOnline, Beritasatu, Liputan6, as of 11 Nov ~10:00 WIB.
- **Do not use:** Doli Kurnia's "DPR/MPR cannot refuse a resignation" (one outlet); Jimly's "only impeachment" (not found); signature counts (12/25/48 conflict). Mahfud MD (CNN 08:54, Suara) is context only.
- Built with delegation per ai-routing.md: an Opus agent did research and script, a Sonnet agent built alur/mundur, a Haiku agent wrote the caption.
- **Voice:** Cartesia Nisa, ~900 chars, 63.0 s narration.
- **Master:** `out/19-makzul-short.mp4` (Windows only), 64.0 s, 30 fps, -14.0 LUFS, -1.0 dBTP.
- **Caption:** `out/caption/19-makzul-caption.txt`, with the photo credit added.
- **Check by ear:** "pemakzulan", "Mahkamah Konstitusi", "Badan Musyawarah", "Puan Maharani".
- **Freshness:** post the evening of 11 Nov. If a resignation letter arrives or HMP is formally filed or scheduled before posting, update `status-0` (re-voice one line).
- **Other lead for 12 Nov:** Komisi III DPR questions the Kapolri on the Listyo wiretap case. Polri's special team (Kabareskrim) is looking into a "makar" angle (Okezone/detik 11 Nov). Avoid "makar" on screen.

**Changed on 11 Nov 2026, afternoon (Windows): KASUS "casefile" look built and test-rendered on kerja; user picked it.**
- **User's choice:** theme `casefile` (paper `#f2efe9`, cards `#fbf9f5`, ink `#151515`, one teal `#1d6b6b`, red `#e8192c` only for stamps, pen rings, strikes and red chips). The red was brightened from `#c8282e` at the user's request ("its enough"). Three alternatives were shown as stills and not picked, but are kept: `casefile-biru` (navy/cobalt), `casefile-manila` (manila/green), `casefile-malam` (dark/amber).
- **How it works (opt-in, other episodes build byte-identical):** new `runtime.look` (only `"casefile"`, validated in `src/config/validate.mjs`, passed through `runtimeConfig`). A theme with `runtime.look` makes `build.mjs` copy `src/templates/casefile-kit.js` to `lib/f1/casefile.js` and load it after cine. `captions.mjs` gets a casefile caption style: paper box, ink outline, spoken word paper-on-teal, key words teal, colours from `runtime.palette`. The themes in `config/themes/casefile*.json` set look + palette.
- **Kit `F1.casefile` (K):**
  - Colours from the palette (dark grounds auto-detected).
  - Layout helpers: `page` (paper grain, push-in, page slide), `head` (folder-tab progress strip, current tab fills teal across the scene, `KASUS #11 / LABEL`), `kicker`, `title`, `card`, `box`, `chip`, `src`.
  - Marks: `stamp` (slams in), `pen` (hand-drawn ring), `strike`, `tick`, `hl` (highlighter sweep), `redact` (bar slides off).
  - Icons: `icon` (sapu, piring, perisai, bus, helm, kalender, bayi, ayah, gedung, dokumen, palu, serikat, kantor).
  - Narrators: `cast` (flattened: Nisa teal hijab + paper top, Beni teal shirt, Muklis batik kept).
  - Composites: `calendar`, `checkRow`, `tile` (numbered evidence), `folder`, `cover` (title cover card for the last ~1 s).
  - Layout contract is in the file header.
- **kerja test:** 8 new wrapped scenes in `episodes/14_kerja/scenes/casefile/*.js`, cued to the existing voice. Hook frame 0 shows the claim; pen ring on "tidak"; redaction bar slides off "PASAL 118 AYAT (6)"; kontrak 2+1+1 bar and big 4 TAHUN; alih daya 5 numbered slots then BUMN → ANAK USAHA (PT) → JASA PENUNJANG; cuti Pasal 118 page with highlighter (only quoted fragments from the script notes, gaps "…"), then tiles; sisi equal columns; cek ticks then "transisi 1 tahun?" struck; vonis folder + KASUS DITUTUP SEMENTARA + cover.
  - The manifest to render it is NOT in `episode.json` (kerja still points at its posted `.html` scenes). It is in `.cache/backup/14-kerja-episode.casefile.json` on Windows only (scenes + sfx + `"theme": "casefile"`). Copy it over `episode.json` to render, then restore.
  - Render `out/design/14-kerja-casefile.mp4` (Windows only): 110.8 s, -14.0 LUFS, -0.9 dBTP (0.1 over the target). It has the OLD red and the TURUN chip overlapping "TOTAL" (both fixed since). The user watched it: "looks good". Comparison stills: `out/design/kasus-themes.jpg` and `out/design/kasus-red.jpg`.
- `npm test` 95 pass, 1 skipped (Windows). No tests for the look yet.
- **Next:** point `new --format kasus` at the casefile look (its scaffold still uses the transit theme and `F1.cine`); add tests (validate `runtime.look`, build loads the kit only when set, caption style); README section; delete unused alternative themes if the user wants.

**Changed on 11 Nov 2026 (WSL): new minimal HotWizz look is the kit default; KASUS redesign mocked up.**
- **HotWizz (user approved: "apply this new rules from now for hotwizz"):** `src/templates/hotwizz-kit.js` rewritten. Near-black `#0b0b0c`, off-white `#f2efe9`, one red `#ff2d3d`; Oswald + JetBrains Mono; photos B&W except the quoted person (colour); story-style progress strip whose current segment fills red across the scene; captions unchanged. Every hw-* template uses it, so re-rendering any older HotWizz episode gives it the new look (posted masters in `out/uploaded/` untouched).
  - New props (`src/templates/hotwizz.mjs`): hw-hook `search` (query types into a search bar, cursor click, then B&W photo + headline; red underline on `*accent*`, red outline stamp); hw-split `toggle {left,right}` (finger flips a toggle that snaps back to a red "?"). RESMI/BELUM JELAS splits get ✓ vs red "?", any other pair gets the same neutral mark on both sides. hw-quote: red highlighter sweeps over `*accent*`. hw-resmi: draw-on ticks.
  - New template **`hw-art`**: monoline icon (`istana`, `dpr`, `gavel`, `dokumen`, `kotak-suara`, `uang`, `hp`, `kalender`; export `ART`), ILUSTRASI label, kicker/headline/sub/source, optional red `stamp`, `cue`. **Indonesian flag is always solid `#e70011` over `#ffffff`** (user: "Stay red white").
  - README retention rule 9 (Minimal look) + template table; tests for search hook, toggle split, all 8 icons, flag colours, validation; `npm test` 96/96. The `new --flash` scaffold is unchanged (golden test): add `search` + `introCover` and an `hw-art` scene by hand in new scripts.
  - Checked by a test render of `fight` in the new look (52.5 s, -14.0 LUFS; episode.json reverted after, posted master restored byte-identical).
- **KASUS redesign (superseded by the Windows entry above, now built):** proposed a light "paper case file" partner to HotWizz: paper `#f2efe9`, ink `#151515`, one teal `#1d6b6b`, red only for stamps; keep narrators but flattened (ink outline, teal hijab, paper top; Muklis batik left as is); folder-tab progress strip filling teal; redaction bar sliding off the hook claim; pen circles/ticks drawing on; pasal page with teal highlighter (quote real clause text, the mock used a summary); numbered evidence tiles with line icons; verdict = folder + red KASUS DITUTUP stamp. Four stills with kerja content were sent; the mock script is in the WSL session scratchpad only (`scratchpad/kasus/mock.mjs`). Waiting on the user's feedback, then a short motion test, then the kit. Also seen: kerja's KONTRAK scene sits mostly empty/blurred at ~20 s.
- **Numbers (11 Nov 04:18):** fight 3,285, gibran 1,699, rans 1,569, kerja 327.1K.
- **Still open:** cross-link comment on gibran; fight analytics; #08 news check (use the new look and a different cover photo); diskon numbers after 11.11; `wizzclip.py` rebrand done 11 Nov; pahlawan decision; aligner fix (never end a line on a spoken number until then).

**Changed on 10 Nov 2026, ~22:00 (Windows): design system for the KASUS + HotWizz redesign.**
- The user wants to redesign the KASUS and HotWizz shorts. The current design language is now a Claude Design System artifact: **"Wizz Indonesia Shorts"** https://claude.ai/artifact/PLNmVSvUGsoZMwT9zpvN2b (private). It was built from `src/templates/hotwizz-kit.js`, `src/runtime/f1/cine.js` (card, verdict, cover, progress), `core.js` DEFAULT_PAL and `config/themes/`. Contents: colour themes `kasus` (transit), `hotwizz` and `warm-desk` with shared token names (ground, card, ink, alarm, highlight, signal, source, hud…); real fonts (Oswald, JetBrains Mono, Bricolage, Nunito Sans); type scale in 1080-canvas px; safe areas (x 72–960, right 120 clear, art ≤ y 1440, cover crop y 240–1680); 10 components with static previews + READMEs (HwHook, HwResmi, HwSplit, HwQuote, HwNumber, HwCover, KasusCover, KasusVerdict, KasusCard, ProgressStrip); brand book (language, attribution, neutrality, motion, retention rules); HotWizz logo and the six cast SVGs as assets. The previews were not checked by eye on the page (no compiled `tokens.css` was listed; if they look unstyled, that is why).
- Redesign observations given to the user: the two series read as two channels (only stamp + progress strip shared); HotWizz follow-up covers are interchangeable (#06 vs #07); too many accents (HotWizz red/yellow/orange, KASUS lime/teal/red); KASUS `ink-soft` grey is ~3.8:1 on the ground. The user hasn't picked where to start (covers, HotWizz scene look, or unifying the series).
- **PDF export:** `out/design/wizz-shorts-design-system.pdf` (Windows only, 1.8 MB, A4: cover, brand book, colour table per series, type, layout/radius/shadow, assets, one page per component), printed with puppeteer-core + local Chrome by a script in the session scratchpad (not kept). The user stopped the visual check of the PDF, so its layout is not verified.

**Changed on 10 Nov 2026, ~21:00 (Windows): `fight` POSTED ~20:55 WIB.**
- **News check ~20:30, nothing changed the story:** no resignation letter to DPR/MPR, no PTUN filing, intent not withdrawn; DPR waits for an official letter (Seantero). New since the build: Doli Kurnia (Golkar, DPR): a vice president's resignation needs no presidential approval, goes before the MPR (Sidang Istimewa within 60 days, Pasal 8(2) UUD), HMP continues either way (CNN 17:51, tirto, Media Indonesia, Tribunnews, Suara): usable for the caption or a comment, no re-voice needed. Yusril's "kalau mau menjelaskan di medsos saja" (Suara 19:48) is single-source: not used. User checked fight's audio by ear: ok.
- **Moved to `out/uploaded/` on this machine:** `16-rans`, `17-gibran`, `18-fight` (`out/` now holds only `08-ump` and `15-pahlawan`).
- **Numbers:** 20:28: kerja 315.5K, #01 259.6K, #02 259.4K, gibran 794, rans 1,149, hapus 5,001, krl 3,726, emas 849, diskon 397. 20:57: kerja 317.3K, gibran 828 (first push fading), rans 1,227, fight 0 (just posted).
- **Advised:** pin fight in place of one Listyo pin; cross-link #06 ↔ #07 (comment on gibran, "Part 1" line on fight); collect fight's 1 h/2 h views and watch time. #06 and #07 covers look nearly identical on the grid (same photo/layout): vary the photo or colour for #08.

**Changed on 10 Nov 2026, ~19:45 (WSL): HOTWIZZ #07 `fight` built and RENDERED (not posted); loop cover; gibran caption updated.**
- **New development (~17:37):** Gibran spoke at Istana Wapres (CNN 17:37, CNBC 17:46, Kompas.id): "Saya tidak ingin dinamika yang terjadi saat ini menjadi polemik politik yang berkepanjangan"; Prabowo's advice "agar saya tetap fight di PTUN … dokumen-dokumen dari SD sampai S1" and coordinate with Dikdasmen for PK at MA. He did not say resign or stay. Yusril (Antara 17:22, Republika, CNN, Suara): "Memang ini sudah tidak bisa diapa-apakan lagi", MA ruling final, Gibran not a party so no PK. So #06's `belum` card "Gibran belum bicara langsung" was already outdated when posted: the user's update comment got community-flagged twice (can't pin), so the update went into the #06 caption instead (short "UPDATE sore" paragraph + source line; `out/caption/17-gibran-caption.txt`). Stats: gibran 510 at 19:12, 566 at 19:20; a later screenshot showed 53 (maybe stale after the caption edit review); rans 987.
- **18 `fight` (HOTWIZZ #07) "Gibran Buka Suara: Tetap Fight di PTUN?"**: 6 scenes (hook with `introCover`, kutipan hw-quote Gibran, saran hw-resmi, yusril hw-quote Yusril, belum split, penutup hw-cover with Gibran face), 741 Cartesia chars, say map fight→"fait", S1→"es satu", PK→"pe ka". Sources S1–S7, context and Do not use in `episodes/18_fight/script-short.md` (single-source items left out: Saan Mustopa, PKS/Golkar HMP, Yusril "tidak ada gunanya", "Jokowi menahan"). Master `out/18-fight-short.mp4` (WSL only) 52.5 s, 30 fps, -14.0 LUFS, -1.0 dBTP; caption `out/caption/18-fight-caption.txt`. Freshness: post by ~05:30 11 Nov. Check by ear: fight, S1, PK, Yusril.
- **Loop rule (user, retention rule 8 in README):** frame 0 = last frame = the title cover card. New `hw-hook` prop `introCover: true` holds the episode's `hw-cover` card for ~0.5 s then fades to the hook (shared `coverCard` in the kit). Also `hw-cover` `loop: true` (tail redraws the hook's frame 0; cover optional then) as the alternative the user did not pick. Validation: introCover needs an hw-cover with `cover`; loop needs an hw-hook; not both. Penutup's line has `after: 1.4` so the end card holds ~1 s after the last word. Tests in `tests/hotwizz.test.mjs`; `npm test` 96/96. First vs last frame of the master: PSNR 47 dB.

**Changed on 10 Nov 2026, ~18:45 (WSL): `gibran` POSTED; rans recovering.**
- **`gibran` posted 10 Nov ~18:45 WIB** (moved to `out/uploaded/17-gibran-short.mp4` here): final 78.5 s, 30 fps, -14.0 LUFS, -1.0 dBTP, 7 scenes (`runtime.case.steps` 7). Changes after the first render: (1) `sebab-0` was cut at "Pilpres 20…": Whisper hears the spoken year as one token "2024", the script words "dua ribu dua puluh empat" got squeezed into 75 ms and `generate.py` cuts at last-word end + 0.18 s. Fixed by re-voicing the line to end "…dua puluh empat lalu." **Rule until the aligner is fixed: never end a narration line on a spoken number** (aligner fix would touch voice code: `npm test`, bump only if the user asks). (2) New scene `respons` (hw-split PDIP vs KUASA HUKUM, silhouettes): PDIP Deddy Sitorus "PTUN tidak bisa menganulir Putusan MA … mengulur waktu" (Kompas, kumparan, Suara, Jawapos) vs Andi Azwan "Buat apa mundur?" (KompasTV, Bloomberg Technoz), labelled as said **before** Istana's confirmation (Koran Jakarta). (3) Gibran's face on the cover via the new optional `hw-cover` prop `cover.person {name, photo, credit}` (`src/templates/hotwizz.mjs` + kit; README template table). Do not use (added): CNN 17:12's unnamed "ya mundur saja" quote; Suara's "tetap menjabat" paraphrase. 78.5 s is over the 60 s rule (user chose the extra balance line).
- **Numbers (~18:50):** gibran 53 right after posting; **rans 915** (from 105 at ~14:00: it picked up in the afternoon as Raffi coverage grew); kerja 310K; hapus 5,000; krl 3,723; diskon 396; emas 849.
- **pahlawan:** not posted; with gibran up, advised to skip 19:00 (or re-voice as a recap; its hook says "hari ini").
- **Follow-up #07 triggers:** Gibran speaks, letter to DPR, intent withdrawn, PTUN filing.

**Changed on 10 Nov 2026, evening (WSL): `gibran` voiced and RENDERED (not posted yet); HotWizz look simplified.**
- **`gibran` master** `out/17-gibran-short.mp4` (WSL only): 66.2 s, 30 fps, -14.0 LUFS, -1.3 dBTP. Caption `out/caption/17-gibran-caption.txt` (includes the MPR 60-day rule, cut from narration). 6 scenes: hook (Gibran photo), **kutipan** (hw-quote, Prasetyo photo + verbatim detik quote "Beliau menyatakan niat untuk mengundurkan diri menghadapi dinamika yang berkembang"), **ptun** (hw-quote, Gibran photo + his request as relayed, kicker DISAMPAIKAN MENSESNEG, verbatim "Memohon untuk diberi kesempatan untuk dapat membuktikan keabsahan dokumen yang dimiliki"), sebab, belum, penutup; `runtime.case.steps` 6. Old `resmi` clips were renamed to `kutipan-0`/`ptun-0` (and their `cartesia.json` entries) so no re-voice was needed.
- Voice changes: "Mensesneg" → "Menteri Sekretaris Negara" (Cartesia mangled it), "meneken" → "menandatangani" (heard as "menekan"), belum-1 now "Istana menegaskan Gibran masih menjabat dan belum resmi mundur…" (Bisnis 10 Nov), penutup is the question only. ~1,390 Cartesia credits in total. Pace 4.9–6.2 syl/s. Check by ear: "Prasetyo" (Whisper "Prasad Yohadi").
- **HotWizz look (user):** theme `config/themes/hotwizz.json` no longer has `runtime.watermark` (no centred HOTWIZZ logo); `src/templates/hotwizz-kit.js` background is plain gradient + scanlines (no drift dots, no red sweep). Test `runtime-helpers` updated to the new contract; `npm test` 96/96. Re-rendering older HotWizz episodes would now drop both.
- **To post:** recheck for a Gibran/Setwapres/Jokowi statement first (update `belum-1` if any), last frame as cover, post tonight ahead of `pahlawan`.

**Changed on 10 Nov 2026, ~16:30 (WSL): BREAKING, HOTWIZZ #06 `gibran` researched and scaffolded, not voiced.**
- **17 `gibran` "Gibran Mau Mundur dari Wapres?"**: Mensesneg Prasetyo Hadi (Istana press conference, 10 Nov ~15:30 WIB) said Gibran met Prabowo that morning for ~2,5 h and stated an **intention** to resign over "dinamika … putusan MK dan MA"; Prabowo "tidak menolak" and gave advice; Gibran asked for a chance to prove his documents at PTUN. Triggers: MA kasasi 742 K/TUN/2026 cancelled his SMA equivalency letter; MK 01/PHPU.PRES-XXIV/2026 (6 Oct) found no proof of an SMA-equivalent diploma but cannot disqualify. DPR: HMP proposal signed (count conflicts 12/25/~50; script says "puluhan"), Puan will follow up. No formal letter, no word from Gibran/Setwapres/Jokowi as of ~16:30. Sources S1–S10 (detik, Kompas, CNN, IDN Times, Jakarta Globe, Reuters, Republika…), Do not use and Before voicing in `episodes/17_gibran/script-short.md`.
- Built per the new retention rules: 8 lines, ~1,000 chars (est. 55–60 s), hook = the fact itself; scenes hook (hw-hook, `people/gibran.jpg`), resmi, sebab (MA/MK), belum (split), penutup (cover "GIBRAN / NIAT MUNDUR / DARI WAPRES" + chip KATA ISTANA). `validate gibran` ok. **Next (Windows laptop):** pull, 5-min recheck (Gibran statement? letter? withdrawn?), `voice gibran`, stills 0/5/10 s, render, caption. **Freshness: post tonight (by ~03:00 11 Nov at the latest); it outranks `pahlawan` at 19:00.**

**Changed on 10 Nov 2026, midday (WSL): `rans` POSTED 11:02 WIB and stalled; new retention rules.**
- **`rans` posted 10 Nov 11:02 WIB** (moved to `out/uploaded/16-rans-short.mp4` here). Before posting, `resmi` became a hand-written wrapped scene `episodes/16_rans/scenes/resmi.js`: our own table of all 8 packages (Kemendikbud rows on line 1, KKP rows on line 2, IG Story Rp575,65 jt and Kehadiran Rp2,52 M highlighted, red TOTAL Rp14.696.955.002, outline visible from the start). Per-package values now have two outlets (Warta Ekonomi 9 Nov + Suara 10 Nov 09:11); the user's Suara link had no table image, and outlet graphics are not used. "Per story" and "Desta cs" are Suara headline framing only (Do not use). Voice unchanged. Previous master `.cache/backup/16-rans-short.before-table.mp4`. Recheck at posting: still no response from Raffi/RANS/KKP/Kemendikbud; coverage grew (Suara ×3, NU Online, Radar Kudus/Jawapos, Investortrust; Fiersa Besari commented).
- **Result:** 24 views at ~1 h, 51 at ~2 h 30, 1 like, 0 shares; average watch 14.0 s of 82.9 s, 3.7% full (traffic sources hidden under 100 views). Diagnosis: hook held, viewers left at ~0:14 during the setup line "ICW menelusuri data pengadaan…" over an empty table (first numbers at ~0:19); 83 s too long; story ~20 h old at posting (same as `hapus`). Leave it up; no re-upload.
- **New rules (user asked):** README "Retention rules" under HotWizz Flash: post within ~12 h of the story (else skip/new angle), shock fact by second 5, no setup line after the hook (attribution in kicker/tag), something new on screen every ~3 s, 45–60 s / 6–7 lines, stills at 0/5/10 s show three different facts, record 1 h/2 h views + watch time. The `--flash` script template (and its golden `tests/fixtures/scaffold/flash/script-short.md`) now carries the rules; `npm test` 96/96.
- **Numbers (10 Nov ~13:30):** kerja 303.7K; HotWizz #02 259.4K, #01 259.4K; hapus 4,992; krl 3,718; kelas 1,010; emas 847 (now once on the grid); diskon 382 (new cover "DISKON 11.11: HEMAT?"). Account 1,022 followers (LIVE unlocked), 20.2K likes.
- **Still today:** pahlawan at 19:00 from the Windows laptop, news check ~16:00 (incl. Raja Juli Antoni PSI item).

**Changed on 10 Nov 2026 (WSL): HOTWIZZ #05 `rans` built and rendered; diskon at 287.**
- **16 `rans` (HOTWIZZ #05) "Rp14,7 Miliar ke Perusahaan Raffi Ahmad?"**: ICW's 9 Nov release from data.inaproc.id (LKPP): 8 influencer packages, Rp14.696.955.002 total, to PT Rans Animasi Indonesia: Kemendikbudristek 2024 ~Rp3,9 M (5 packages, derived), KKP 2025–2026 ~Rp10,8 M (3 packages); ICW points at Raffi's Utusan Khusus Presiden role (since 22 Oct 2024, KKP contracts after it) and package names citing the RANS channel and @raffinagita1717; asks BPKP/inspectorate audit. Framed as "dugaan ICW, bukan putusan"; no "korupsi"/"buzzer". Sources S1–S7, Do not use and Before posting in `episodes/16_rans/script-short.md`. **Not verified:** ICW's own release (antikorupsi.org reset), inaproc records (JS-only), no Kompas/detik/CNN/Tempo pickup and no response from Raffi/RANS/KKP/Kemendikbud as of 10 Nov midday; per-package values were Warta Ekonomi only at build time (Suara confirmed them later; now on screen).
  - Built with `new --flash`, 5 template scenes: hook (hw-hook with photo), resmi, soal (hw-resmi "YANG DISOROT ICW"), belum (hw-split DIMINTA ICW vs BELUM ADA), penutup (hw-cover). Frame 0 "RP14,7 MILIAR · KE PERUSAHAAN RAFFI?"; cover "RP14,7 MILIAR / KE PERUSAHAAN / RAFFI AHMAD?" + chip TEMUAN ICW. Gotchas: hw-resmi's default kicker is "TERKONFIRMASI" (overridden to "DATA LKPP VIA ICW"; set `kicker` for allegations); long hw-resmi titles and hw-cover cta lines overflow (keep ≤ ~18 chars); cues are per section and match the first occurrence.
  - New photo `assets/shared/people/raffi-ahmad.jpg` (Commons `Raffi-Ahmad-2020_(cropped).jpg`, CC BY 3.0, uploader's own-work claim; the PD 2024 Utusan Khusus files are only ~190×280). Recorded in `people.json` and the people README.
  - Cartesia Nisa ~1,270 credits (first run on WSL; `.env` now exists here), no tighten; narration 81.9 s; pace 5.2–6.4 syl/s (spread ~23%). Whisper: ICW "i-ce-we" ok; check by ear "PT Rans" (heard "veterans", resmi-0) and "Kemendikbudristek" (resmi-1). Master `out/16-rans-short.mp4` (WSL only) 82.9 s, 30 fps, -14.0 LUFS, -1.0 dBTP. Caption `out/caption/16-rans-caption.txt`. Posted 10 Nov 11:02 (see the midday entry above).
- **diskon** at 287 views ~1 day after posting (below the KASUS ~700–940 baseline); advice: fix the cover via Edit post, pin a comment, no re-upload; collect retention/For You share.
- Lead for the pahlawan 16:00 check: Maklumat alone says three PSI figures quit the party in a day, incl. Raja Juli Antoni (party, not ministry); verify before touching `resmi-2`.

**Changed on 9 Nov 2026, night (Windows): HOTWIZZ #04 `pahlawan` built; Wizz Clip brand canvas; diskon slow start.**
- **15 `pahlawan` (HOTWIZZ #04) "10 November: Mahasiswa Turun, Apa Tuntutannya?"** (user picked the demo explainer over "10 eks Kapolri di Hambalang" and "Pahlawan Nasional 2026"). Built with `new --flash`, 5 scenes: hook (hw-hook, BEM PTMA silhouette), resmi (BEM PTMA #PulihkanIndonesia at Tugu Tani, 5 demands, remove Menhut Raja Juli Antoni, "murni kritik"), fmn (FMN "10 November Memanggil"), belum (split: Dudung "bukan demo besar", TNI siaga / bukan Siaga 1 vs crowd 500–800?, FMN list not published), penutup (Surabaya 1945 + cover "10 NOVEMBER MAHASISWA TURUN · APA TUNTUTANNYA?"). Sources S1–S8 and Do not use (Maklumat Matraman, ex-BIN "Geng Solo" claim, "makar", MA ruling on Gibran's SMA letter, protester photos) in `episodes/15_pahlawan/script-short.md`. Cartesia Nisa ~1,400 credits (resmi-1 re-voiced once to cut a comma list), then `tighten.py`; narration 72.6 s; pace 5.1–6.5 syl/s (spread 27%, six lines 5.1–5.7). Master `out/15-pahlawan-short.mp4` 73.6 s, 30 fps, -14.0 LUFS, -1.1 dBTP, lint 0 errors. Caption `out/caption/15-pahlawan-caption.txt`. **User will post on 10 Nov at 19:00** (after the demo): advised to check news ~16:00–17:00 and update `belum-1` (crowd size) or the belum scene with what happened (1–2 lines, ~150–300 credits, ~5 min render); post as is if the day stays quiet.
- **Other 10 Nov leads (not built):** Prabowo received 10 former Kapolri at Hambalang on 8 Nov (Kompas, CNBC, CNN, detik, Liputan6); Kabareskrim denied the Tito/Idham suspect rumour (CNN, Liputan6). 18 new Pahlawan Nasional on 10 Nov incl. Margono Djojohadikoesoemo (Prabowo's grandfather) and journalist Udin (detik, NU Online, Kompas.id). MA kasasi 742 K/TUN/2026 (30 Oct) declared Gibran's SMA equivalency letter invalid (CNN, Kompas, detik, kumparan): possible #05. UMP 2027: KSPI asks 7.5–9.5%, no official number until end of Nov, Menaker says UU 27/2026 Pasal 139 applies: KASUS candidate building on kerja. Jokowi diploma putusan sela and Roy Suryo hearing on 11 Nov.
- **Numbers (9 Nov evening):** kerja 245.4K; HotWizz #02 259.2K, #01 258.2K; hapus 4,947; krl 3,650; diskon 87 about 3 h after posting. Profile grid: big title-only covers get the views; diskon's cover is the "KASUS DITUTUP" outro card (no title, like ihsg at 269). Advised: change diskon's cover via Edit post if TikTok offers it, don't delete/re-upload. Emas appears twice on the grid (830 and 312); ask whether one should be private.
- **Wizz Clip brand canvas:** https://claude.ai/artifact/XDNewR7Rnb1prQVkuQhsJy (private; avatar 800×800, banner 2560×1440 with safe-area guide, Shorts layout 1080×1920), rebuilt from the user's PDF `Wizz_Clip_Brand_Assets_3_Designs.pdf`: clapperboard logo + "Wizz Clip" (Plus Jakarta Sans 800) with yellow underline, yellow `#FFD21F` on near-black, hook as a yellow slanted Barlow Condensed italic bar, Sumber pill. `tools/clip/wizzclip.py` still renders the old red hook and text watermark; offered to update it before 19 Nov.

**Changed on 9 Nov 2026, evening (Windows): pulled refactor v2, caches re-keyed, tests made Windows-safe.**
- Moved posted `out/11-diskon-short.mp4` to `out/uploaded/` on this machine (only `08-ump` is left in `out/`).
- All 11 voice caches here (diskon emas ihsg inflasi judol kelas kerja krl paylater rupiah ump) re-keyed to state v4 with `voice <id> --adopt` (narration digest unchanged). `--restamp` refused on every one: this machine has no cached Whisper alignment (`MOTION_NO_MODELS=1 but hook-0.wav has no cached Whisper alignment`). No synthesis, 0 Cartesia credits. `sync --all` then rebuilt 11 ok; durations match the masters (diskon 80.47 s, kerja 110.73 s, krl 155.6 s, emas 133.9 s, kelas 117.57 s). sadap, ksp and hapus have no voice cache on Windows (rendering them here would make new takes).
- `npm test` on Windows was 93/96; fixed in the tests only: `master-storage` normalises `\` to `/` before comparing argument arrays; `cli` SIGINT/SIGTERM test skips on win32 (no POSIX signals); `scene-wrapper` cleanup retries `fs.rm` (Windows `EBUSY`). Now 95 pass, 1 skipped, 0 fail.

**Changed on 9 Nov 2026 (WSL): refactor v2 — shared engine hardening (committed as `c5b0bd7`).**
- **Modules changed (uncommitted):** voice `src/pipeline/voice.mjs`, `tools/voice/{generate,cartesia}.py`, new `tools/voice/versions.json` (state v4, see below; new `--offline`, `--restamp`, `--adopt`, `--adopt-structural` flags); output `src/pipeline/{master,storage,lock}.mjs` (measured QA line, EXDEV-safe publish); runtime `src/runtime/f1/{core,cine,world}.js`, `src/runtime/timing.mjs`, `src/templates/hotwizz-kit.js` (additive helpers); config `src/config/{episodes,validate}.mjs` (strict schema, unique ids and numbers), `src/pipeline/build.mjs`; CLI `scripts/motion.mjs`. Plus 9 new test files (`npm test` 96/96).
- **New reusable components:** `F1.PAL` and `runtime.palette` (fixed key set: bg, paper, ink, muted, source, red, accent, teal, tealDark, drift, haze); themes `config/themes/transit.json` and `warm-desk.json`; `runtime.case.name`; `C.verdict`, `C.cover`, `C.card`, `W.checklist`, `W.drift`, `W.sweep`, `F1.fmt.id/rp`, `F1.countUp`, `F1.sceneCtx`. New `.js` wrapped scenes (`src/templates/scene-wrapper.mjs`) with manifest `bg` and `sfx: [{at, file, vol}]`. New formats `config/formats/{default,hotwizz-flash,kasus}`: `new --format kasus` builds four `.js` scenes with no copied engine code. New `scripts/regress.mjs` (`capture|compare|stills|stills-compare`) supersedes `scripts/verify-migration.mjs` for scene checks; the old file is still in the repo.
- **Episode migration outcome:** only 12 `hapus`, 13 `krl` and 14 `kerja` changed: pasted DRIFT/SWEEP removed (21 scenes, net -49 lines), pixel-identical (55 stills identical). 01–11 have no source change. No `out/` file, posted video or voice cache was touched.
- **Verification (WSL, commands actually run):** `npm test` 96/96 (16 files); `validate --all` 14 ok; `sync --all --check` 6 ok (sadap ksp hapus diskon krl kerja), 8 "voice cache missing" (01–08 have no cache here); `regress compare` synthetic 14/14 PASS, voice timing 6/6 PASS; 104 stills of six episodes byte-identical; lint 0 errors for the six cached episodes; `voice diskon|krl|kerja --offline` with no API key and a dead proxy: 0 credits, all lines unchanged. Test renders went to `.cache/regress/render/` only: krl 60 fps (155.61 s, -14.0 LUFS, -1.0 dBTP); kerja 30 fps (110.74 s, -14.0 LUFS, -1.0 dBTP). Record: `docs/refactor-v2/results.md`.
- **Known limitations, not verified:** 01–08 have no pixel or render check on this laptop (no voice cache; Supertonic would make new takes). `--adopt` and `--adopt-structural` are tested on fixtures only. The Windows laptop has not run any of this. `.cache/migration-baseline/` is absent here. These markup checks are not fidelity sign-off for posted videos.
- **Deferred (not in v2):** DRIFT/SWEEP dedupe in 06 and 07; posted `.html` scenes to `.js`; cover/hw-cover unification; episode-specific kits (CAL/ICON/BADGE, trains, bars); dead runtime pruning; migration-script archive and edge-tts/`importLegacy` removal; raw deletion, FLAC, declarative tighten, per-line dictionary key, requirements split; `toLocaleString` and `f % 2` in posted 01/02. Contracts: `docs/refactor-design.md`, section "v2 contracts (Nov 2026)".
- **Windows laptop, after `git pull` (no synthesis, no billing):**
  1. `pip install -r requirements-lock.txt` is unchanged; no new install.
  2. Every existing voice cache is state v3, so it is stale. Re-key each episode one at a time with `node scripts/motion.mjs voice <id> --restamp`. It rebuilds offline from the existing caches and refuses to write if anything differs; keep the audio and manifest bytes.
  3. If `--restamp` refuses, fall back to `voice <id> --adopt` (exact narration digest only), then `voice <id> --adopt-structural` (files or Cartesia only).
  4. Never run plain `voice <id>` or `render <id>` on a posted Supertonic episode unless re-voicing is intended. A stale cache is regenerated by both commands, so restamp first. Check `narration.source` in `episodes/<NN>_<id>/narration.json` before running.
  5. Case numbers: plain `new` still sets `KASUS #<episode number>`. Use `--format kasus` for the KASUS series, which takes the next free KASUS number. `--flash` numbers `HOTWIZZ #NN` from existing hotwizz episodes.

**Changed on 8 Nov 2026, afternoon (Windows): `kerja` posted; new YouTube clipper tool for GTA 6.**
- **14 `kerja` (KASUS #11) was posted on 8 Nov** and moved to `out/uploaded/`; it had 5 views right after posting and **2,200 views later the same day** (well above the KASUS baseline of ~700–940; similar pace to krl), and **132K views by 9 Nov** (biggest KASUS video so far; advised: pin it, post `diskon` anyway by the morning of 10 Nov, 148.7K views, 5,031 likes, 152 comments on the morning of 9 Nov; 200.8K by 13:30). TikTok account @wizzindonesia: 871 followers, 17.7K likes on 9 Nov; pinned are HotWizz #02 (259.1K) and #01 (257.5K). **User decided: no follow-up for now.** Caveat found on 9 Nov: Pasal 118(6) is conditional ("Dalam hal Perusahaan menerapkan cuti bersama…"); cuti bersama is optional for private companies (Kemnaker: "fakultatif"), so kerja's hook "tidak boleh memotong" omits that condition. Pasal 282's sanction covers only 118(1), (2), (5), not (6). SKB cuti bersama 2027 (signed 15 Sep, before the law) still says cuti bersama reduces annual leave. Research notes (magang Pasal 36–38, haji Pasal 119/149(2)(e), BUMN/BUMD Pasal 1 angka 8, Lapor Menaker) were in the session scratchpad only; redo them if a follow-up is wanted. Collect its watch time vs 111 s, completion rate and For You share. **11 `diskon` (KASUS #09) was posted on 9 Nov at about 15:50 WIB** while `kerja` was still climbing; the WSL copy was replaced by the final Windows master from Drive (80.5 s, -14.0 LUFS, -0.8 dBTP; old Supertonic copy in `.cache/backup/`) and moved to `out/uploaded/` on this machine. Windows machine to do: move its `out/11-diskon-short.mp4` to `out/uploaded/`. Collect its numbers. 13 `krl` was at 3,375 views on 8 Nov (plateaued since the evening of 7 Nov); its watch time, completion rate and For You share are still to be collected.
- **New side project: "Wizz Clip ID"**, a YouTube Shorts clipping channel for the GTA 6 launch on **19 Nov 2026**, clipping Indonesian and US streamers through paid clipping campaigns only (permission). The user's existing personal YouTube channel (909 subs, dormant, viewers mostly Indonesian) will be renamed to Wizz Clip ID (`@wizzclipid`; reserve `@wizzclips` for a later US channel); advised to move it to a Brand Account and make the old personal videos private. YPP lower tier: 500 subs met; needs 3 uploads in 90 days and 3M Shorts views in 90 days. Campaign platforms found (third-party lists, late Oct): US = Content Rewards (Whop), Vyro, Reach (Kai Cenat pool, Lacy pool incl. Shorts, IShowSpeed, MrBeast); ID = Motion Klip (Windah Basudara, Rucas, GTID), Clippo, Ternak Klip, AyoKlip. No GTA 6 campaign existed on 8 Nov; check daily from ~17 Nov. Rules: no leaked pre-release footage, mute in-game licensed radio (Content ID), add Indonesian subtitles/hook/credit (YouTube "reused content").
- **9 Nov: channel renamed to "Wizz Clip" (no "ID", user's choice; one channel for ID and US streamers).** "Wizz Clips" was rejected by YouTube on the personal channel ("This name can't be used"); "Wizz Clip" saved. Brand Account move postponed (optional; do it before the first monetised payout). Clip watermark text changed to "WIZZ CLIP". Handle `@wizzclipofficial` (`@wizzclip` was taken). Old personal videos made private (9 Nov). Still to do: description (bilingual draft given), avatar, banner, join Motion Klip + one US campaign platform.
- **Clip pipeline `tools/clip/wizzclip.py`** (README in `tools/clip/`): `fetch` (yt-dlp, `--from/--to` sections), `frame`, `streamer add` (facecam rect presets in `tools/clip/config/streamers.json`, empty so far), `find` (faster-whisper `small` on CPU + loudness spikes + hype keywords from `config/keywords.json` → ranked `candidates.json`), `cut` (1080×1920 30 fps, layouts `stack`/`blur`/`full`, karaoke captions with the current word yellow, red hook title for 3 s, "Wizz Clip ID" + "Sumber: @credit", `--mute` ranges, `--srt` for edited/translated captions, -14 LUFS). Uses the root `.venv`; `yt-dlp==2026.10.26` added to `requirements-lock.txt` (the WSL laptop must `pip install -r requirements-lock.txt`). Scratch in `.cache/clips/<slug>/`, clips in `out/clips/`. Tested only on a fake testsrc stream with `kerja` audio (`find` ~50 s per 100 s on CPU); the score heuristic still needs tuning on a real stream. Known limits: long hook words can overflow the title box; `--srt` word timing is approximate. **First real test (8 Nov evening):** Windah's Nusantara Fighter stream (`Brtla3XZODw`, 20:00–30:00, slug `windah-nf`): fetch took 16 min (connection ~380 KB/s, section cut re-encodes), `find` 4.5 min, top pick correct (loss + "anjir kalah gue", +7 dB), `cut` 30 s → `out/clips/windah-nf-01.mp4` (practice only, not for posting: the game shows a Jokowi caricature and the user hasn't joined Windah's Motion Klip campaign). Fixes from that test: `fetch` passes `--js-runtimes node` (YouTube needs a JS runtime); `stack` now fits the facecam over its own blur (cut-out cams like Windah's keep the whole head), puts the hook title on the facecam/gameplay seam (bigger, 18-char wrap), and `--focus 0..1` (per clip, or saved per streamer with `streamer add --focus`) picks the gameplay crop; for games where action moves across the screen use `--layout blur`. Preset `windah` = facecam `1560,690,360,390` (bottom-right cut-out), credit `@windahbasudara`. Windah has scheduled "GTA VI SIAP TAMAT 100%" (`45r3OyaxvFE`) for launch day 19 Nov; on launch day fetch only 5–10 min sections.

**Changed on 7 Nov 2026, evening (Windows): 11 `diskon` re-voiced with Cartesia; new KASUS #11, episode 14 `kerja` built.**
- **11 `diskon` (KASUS #09):** research rechecked 7 Nov (BRI 11.11 terms live and unchanged, D2–D5 reachable, no new official 11.11 finding; caption source date now "per 7 Nov"). Narration `source: "cartesia"`, Beni `cartesia.speed 0.85`, `say` Populix → "populiks" (`say` IS applied in cartesia mode via `respell` in `cartesia.py`; the note above saying it is ignored is wrong). Clips in `episodes/11_diskon/voice-lines/`, ~1,400 chars billed. Re-rendered at 30 fps with the looping bed: `out/11-diskon-short.mp4`, 85.3 s, -14.0 LUFS, peak -0.9 dB, lint 0 errors. Old Supertonic master: `.cache/backup/11-diskon-short.before-cartesia.mp4`. To check by ear: `cek-0` first word "Undang-", "obral", "separuh", "coret"; bed reaching the end. Post after `kerja`, before 11 Nov.
- **14 `kerja` (KASUS #11) "Cuti Bersama Tak Potong Cuti Tahunan?":** explainer on **UU No. 27 Tahun 2026 tentang Pelindungan Ketenagakerjaan** (paripurna 6 Oct, signed and promulgated 28 Oct, LN 2026 No. 179, in force on promulgation per Pasal 313; implementing rules within 1 year, Pasal 312; revokes UU 13/2003, Pasal 311; Cipta Kerja only partly). Facts verified against the PDF on peraturan.bpk.go.id with pasal numbers in `episodes/14_kerja/script-short.md` (S1–S14): cuti tahunan ≥ 12 hari after 12 months, paid, cuti bersama does not reduce it (Pasal 118(5)-(6), 123); cuti melahirkan 3 months full pay (121, 123); cuti ayah 2 + up to 3 days (124); PKWT 2 + 1 + 1 = 4 years (82(2)); outsourcing limited to 5 service types, BUMN via subsidiary PT (95–97); magang ≤ 6 months (38); ijazah may not be held (78). Kemnaker's "1-year transition" is not in the text. The user mentioned a "new draft UU published this week" with paid-leave points; none was found for 1–7 Nov (closest: the enacted law and 7 Nov leave explainers), so nothing is labelled draft. "tidak lagi memotong" was softened to "tidak memotong" because the before/after vs old rules is unverified. Hook B (user's choice) leads with cuti bersama.
  - Build: 8 scenes (hook status kontrak alihdaya cuti sisi cek vonis) by a Sonnet agent in the krl transit palette, 30 fps, Cartesia (~1,730 chars), **no music bed** (user adds a TikTok instrumental at 10–15%). Master `out/14-kerja-short.mp4`, 1080×1920, 30 fps, ~118 s (longer than the 100–110 s plan; Cartesia read slower here), -14.0 LUFS, peak about -0.8 dB. Caption `out/caption/14-kerja.txt`. Scene source helpers (`build.py`, `kit.js`) stayed in the session scratchpad; edit `scenes/*.html` directly. To check by ear: Beni's "BUMN", "cuti" (hook, vonis), "naskah" (sisi), "Kemnaker" (cek). Cover card has a small KASUS #11 stamp above the title.
  - **Posting order (user):** `kerja` first (8 Nov), then `diskon`, before 11.11. KASUS numbers will appear out of order (#10, #11 before #09).
- **8 Nov 2026 (Windows): male voices tightened in `diskon` and `kerja`** (Muklis/Andi paused 0.2-0.7 s mid-line, Beni 0.5 s). (1) Speeds: Beni `bog` `cartesia.speed` 0.85 -> 1.0, Muklis `mog` gets `cartesia.speed 1.08` in both narrations; only male lines re-voiced (578 chars diskon + 1,059 chars kerja; Nisa's clips reused, no `--force`). (2) New `tools/voice/tighten.py` (free post-process): shrinks internal silences > 0.15 s (RMS < -35 dBFS, 10 ms windows) to 0.12 s with 10 ms crossfades, keeps leading/trailing silence, updates `sha256` (not `key`) in `voice-lines/cartesia.json`; usage `.venv\Scripts\python.exe tools/voice/tighten.py --dir episodes/<NN>_<id>/voice-lines --voice 04b567df a053f6bc [--dry-run --max 0.12 --min 0.15]` or pass wav paths. It must be re-run after any male line is re-synthesised. `voice <id>` afterwards reuses everything (0 chars). (3) New masters: diskon 80.5 s (was 85.3), kerja 110.8 s (was 118.0), -14 LUFS. Backups: `.cache/backup/*.before-tighten.mp4` and `*-voice-lines-before-tighten/`. Check by ear for clipped word starts: "Lho, berarti?" (diskon struk-1) and "BUMN" (kerja alihdaya-1). diskon still has no title-only cover card (predates the rule); offered, not added.
- New memory rule: never name an e-commerce platform anywhere, including in chat; say "e-commerce".

**Changed on 7 Nov 2026 (Windows machine): 13 `krl` revised, re-rendered and POSTED (~12:00 WIB, 7 Nov).**
- **Cartesia API voice provider** (`tools/voice/cartesia.py`, wired in `src/pipeline/voice.mjs`, validated in `src/config/validate.mjs`, test `tests/cartesia.test.mjs`; `npm test` 25/25). Enable per episode with `narration.json` `"source": "cartesia"`; it synthesises each line to `voice-lines/<section>-<i>.wav`, then reuses the files-mode alignment. Per-line cache key (text + voice + model + speed + dictionary), so only changed lines are billed; `--force` re-bills everything. Voice ids are in `config/speakers.json` → `<spk>.cartesia.voice`: Nisa `wec` = Intan `f3b7c445-…`, Muklis `mog` = Galang `04b567df-…`, Beni `bog` = Andi `a053f6bc-…` (Cartesia's only two Indonesian male voices; user picked by ear). Per-speaker overrides go in narration `speakers.<spk>.cartesia` (krl sets Beni `speed: 0.85`, because Andi read 8.3 syl/s vs 5–7 for the others). Pronunciation dictionary `config/cartesia-pronunciation.json` (KRL, DPR, INKA in IPA; KAI as "ka a i", not yet confirmed by ear). The supertonic `say` map is ignored in cartesia mode. Helpers: `python tools/voice/cartesia.py voices|samples|dict`. **Key:** `CARTESIA_API_KEY` in root `.env` (now in `.gitignore`); the WSL laptop needs its own `.env`. **Credits:** there is no API endpoint for the balance; estimated ~13,700 left (17,471 − ~1,020 samples/tests − 2,343 krl − 412 Beni re-voice). Check the dashboard.
- **Transit palette for krl** (user approved; idea: each KASUS topic gets its own palette): backgrounds `#dfe8ee` + tints, concrete greys, teal `#3d7480`/`#2f6a6e`, KRL red `#d0413a` unchanged. Only the colours in the scene files changed; shared `cine.js` is unchanged.
- **`sisi` merged with "kenapa dulu KAI mau impor?"**: Nisa's question, then Muklis on 102 trainsets "kurang dari kebutuhan" (104/105 not shown, because sources differ), used 1–2 months vs imported new 1–2 years, Bobby's "transisi" ~10 years, INKA × foreign makers. New sources S13 (Fortune IDN, Industry.co.id) and S14 (Katadata, RCTI+/iNews, Investortrust). The scene shows a 102 counter, BEKAS/BARU dilemma cards, a TRANSISI timeline and industry rows. `padat` line 1 was shortened (1,1 juta stays in the hook).
- **Master:** `out/uploaded/13-krl-short.mp4`, 1080×1920, 60 fps, 155.6 s, -14.0 LUFS, sample peak -0.9 dB, lint 0 errors. The old Supertonic master is at `.cache/backup/13-krl-short.before-transit.mp4`. Caption `out/caption/13-krl.txt` was updated with the dilemma hook question and the S14 source line. Posted with its own baked bed (no TikTok sound advised, or instrumental at 5–10%).
- **To collect:** krl views/retention, and whether Cartesia voices beat Supertonic for watch time. The user still has to confirm "KAI" by ear (`padat-0`).
- HOTWIZZ #03 `hapus` reached 4,664 views by the morning of 7 Nov.

**Changed on 7 Nov 2026, afternoon (Windows): faster HotWizz workflow (we kept posting HotWizz late).**
- **HotWizz Flash scene kit:** six data-driven shared templates in `src/templates/hotwizz.mjs` (validation + scene generation) and `hotwizz-kit.js` (drawing, copied into each scene), registered in `src/templates/registry.mjs`: `hw-hook` (photo + name + claim, visible at frame 0), `hw-resmi` (2–4 sourced facts), `hw-split` (RESMI vs BELUM JELAS, equal columns), `hw-quote`, `hw-number`, `hw-cover` (closing lines + title cover card). Props, cue words and photo credits are validated. `node scripts/motion.mjs new <id> --title … --category Berita --flash` creates a 5-scene manifest (hook, resmi, belum, kutipan, penutup) with the hotwizz theme, the next `HOTWIZZ #NN`, 30 fps, no bed, Cartesia with Nisa only. Recipe with time targets, prop table and example JSON are in README ("HotWizz Flash"). `npm test` 29/29. It was tested on a deleted fictional demo (`99_flashdemo`): stills 13 s, sync 0.3 s; contact sheets are in `%TEMP%\motion-stills\flashdemo\`.
- **People photo library:** `assets/shared/people/` (README has the crop/grade/licence rules; `people.json` holds slug, name, role, on-screen credit, Commons URL, author, licence). 15 public-domain official portraits, 450×600, same eye line and auto grade: prabowo, gibran, jokowi, listyo-sigit (2026 KSP portrait), listyo-kapolri (uniform), suyudi (Kapolri), agus-subiyanto, ksal-muhammad-ali, prasetyo, yusril, pramono, puan, dasco, suahasil (Menkeu), bahlil. Skipped (silhouette): Roy Suryo (only a 2017 low-res DPR portrait) and dr. Tifa (only a CC BY 3.0 Antara TV screenshot). Raw downloads in `.cache/people-raw/`; contact sheet `%TEMP%\motion-stills\people-sheet.jpg` (still shows a dropped Roy tile). **Roles in people.json are unverified:** Suyudi as Kapolri and Listyo as KSP since 1 Oct 2026, Suahasil as Menkeu (start date disputed), Pramono not checked; confirm with 2 outlets before putting a title on screen.
- **News alert routine** (cloud, claude.ai routine "HotWizz news alert", `trig_01RUkdDotC1mvSFAAFguM9yo`): Sonnet checks the watchlist at 06, 09, 12, 15, 18 and 21 WIB and logs ALERT/WATCH/QUIET rows in the Claude Doc "HotWizz Alerts" (https://claude.ai/artifact/DXpmDKP9XiP3XNioNhSfJi). On ALERT it emails nabhanibrhm@gmail.com (subject "[HotWizz ALERT] …"; the user is adding a Gmail filter). The watchlist (Listyo wiretap case, TNI AL troops, Jokowi diploma cases 11–12 Nov, viral national news) lives in the routine prompt, not the repo (GitHub isn't connected to the Claude account); update it via RemoteTrigger after the 11–12 Nov hearings. **Docs log doesn't work (7 Nov):** the Claude-Docs connector is attached but its tools never load in cloud runs, so the 12:00 and 15:00 checks stopped without researching. The prompt now has a fallback: research anyway, dedupe against its own '[HotWizz ALERT]' emails from the last 2 days, email ALERTs only. Test run and the 18:00 check worked (QUIET, ~30 s, no email). The doc gets no rows; the user hasn't picked between email-only, a daily digest email, or a repo log (needs GitHub connected). Runs are shallow (search results only); offer a deeper prompt if alerts get missed. Leads from the runs to verify with 2 outlets: Listyo reportedly detained (Mako Brimob / Mabes Polri) and removed as KSP head around 5–6 Nov; diploma rulings dated 23 Jul (dr. Tifa) and 19 Oct (Roy Suryo) conflict with our research. 13 krl: 52 views at 1.5 h, 310 at 3.5 h, 3,306–3,316 by the evening (then flat for a while).

**Changed on 6–7 Nov 2026 night (Windows machine):**
- **KASUS #10, episode 13 `krl` built and rendered** ("Impor KRL Bekas Batal: Kereta Baru, Tapi Kapan?"): `out/13-krl-short.mp4` on this machine only, 1080×1920, 60 fps, 160.1 s, -14.1 LUFS, sample peak -0.7 dB. To post on 7 Nov. Caption `out/caption/13-krl.txt`. Supertonic voice (Muklis/Nisa/Beni), bed loops. 7 scenes (hook padat batal inka hitung sisi vonis) drawn by Sonnet scene agents with an animated generic KRL train, crowds, factory, depot; title cover card at the end of `vonis`. Facts and sources S1–S12 in `episodes/13_krl/script-short.md`. Story: Dirut KAI Bobby Rasyidin cancelled the used-Japanese-KRL import on 5 Nov after meeting Prabowo (no outlet says Prabowo ordered it; script says "usai bertemu"); 23 new trainsets mainly from INKA; INKA delivered 7 of 16, 2–3/yr vs target 8, recall Sep; >90 trainsets retire 2026–2034; "hitungan sederhana" 23÷3 ≈ 8 years vs 23÷15 ≈ 1,5 years.
  - **Known issue:** per-line pace spread is about 35% (short lines read faster). Not fixed; needs per-line speed tuning if the user minds. The first take was 174 s and was trimmed to 160 s (Nisa's vonis line and the sisi question removed).
  - **Episode numbering:** 13 went to `krl` because it was built first; the TNI AL troop story (HOTWIZZ #04) becomes **14 `pasukan`** if built.
- **HOTWIZZ #04 troop research updated (6 Nov night):** now 2+ outlets for the 20,980 total and the stages (Asops KSAL Laksda Yayan Sofiyan: 2,100 / 5,740 / 13,140 on standby at base; Metro TV, Beritasatu, Rakyat Merdeka; Kompas.id headline), STR/96/2026 dated 2 Nov (CNA, Kompas, Antara), Panglima Agus: 3 alert levels, no specific threat named (Kompas Bandung, Okezone, CNA), Kadispenal Tunggul: Banten exercises at Tanjung Burung/Tanjung Pasir and Rancecet (Kumparan, Merdeka, IDN Times, CNA), Kapuspen Nas: routine, not linked to the wiretap case or the 10 Nov demo, no "Siaga 1" (Kompas.id, CNN, detik, IDN Times). Still single-source: Deng Ical's simulation claim, FMN's 10 Nov demo call. Angle "20 ribu prajurit ke Jakarta: ini yang resmi, ini yang belum jelas"; no coup speculation, avoid "makar" on screen.
- **HOTWIZZ #03 `hapus` reach:** 693 → 886 → 1,342 views on the evening of 6 Nov, vs 100k first evening / 250k+ total for #01 and #02. All videos are on ONE TikTok account; the judol strike (~3 Nov) came before #01/#02 went viral, so the strike is ruled out. Likely causes: posted ~20 h after the news broke and the hook led with an unknown name. Lesson for HotWizz: post within hours, put a famous name in frame 0. Analytics (For You %, first-3-s drop) still to collect. The user is unsure a Jokowi-diploma episode would draw now.
- Moved posted `06-emas-short.mp4` and `12-hapus-short.mp4` to `out/uploaded/` on this machine.

**Changed on 6 Nov 2026 (WSL machine, no code changes):**
- **06 `emas` was posted on the morning of 6 Nov**, a day earlier than planned; it had 19 views after 30 minutes, 59 a few hours later, then 438 and 681 by the afternoon, and 703 in the evening (plateauing). Its retention numbers are still to be collected. That is ahead of 07's organic pace (07 had about 939 views, about 489 of them TikTok "platform support" bonus views). The slow first hours were probably the early-morning post time. The user pinned a HotWizz video; the advice was to keep it and also pin the best KASUS video. Pre-post check of the master: -14.0 LUFS, true peak -0.1 dBTP from one moment at about 0:22 (every other second is below -0.5 dB), and no clipping. The caption `out/caption/06-emas.txt` was posted unchanged; its figures match the rewritten narration. Ask for 24-hour analytics on 06 and 07 (average watch time, completion rate, For You share, first-3-second drop-off) before making the 60 fps KSP format standard.
- **Windows machine to do:** move `out/06-emas-short.mp4` to `out/uploaded/`. Google Drive's "Other computers" copy is a one-way backup, so it was not changed from this machine.
- This WSL `out/` now mirrors the Windows layout. 06, 08 and 11 and every caption were copied from `G:\Other computers\My Laptop\out` (reachable from WSL only through `powershell.exe`; G: is not mounted). 06, 09 and 10 are in `out/uploaded/`, 08 and 11 are in `out/`, and all captions are in `out/caption/` (HotWizz keeps the `<NN>-<id>-caption.txt` file name).
- **Cartesia:** the user plans to generate the voice with Cartesia, but no clips were found on Drive. They go into files mode: `episodes/<NN>_<id>/voice-lines/<section>-<i>.mp3|wav`, each clip reading its line exactly as written, with `narration.source: "files"`. Back up an existing master before re-rendering. 06 was posted with the Supertonic voice and is not re-voiced.
- This machine has no voice cache for `emas`; `sync emas` reports it missing. Re-rendering 06 here would synthesize new Supertonic takes.
- **HOTWIZZ #03 started: episode 12 `hapus`** ("Tersangka Keempat: Siapa yang Setujui Hapus Sadapan?"). The hard development: on the evening of 5 Nov, Bareskrim (Dirtipidsiber Brigjen Suhermanto) named **Irjen Slamet Uliandi (SU)** the fourth suspect. He is not detained (police say he is ill after a stroke), and police say he approved Ahrie Sonta's early-October request to delete the wiretap results. Kompas, CNBC Indonesia, detik and KompasTV all report it. Only the draft `episodes/12_hapus/script-short.md` is written (6 scenes, 12 narrator lines, about 215 words, about 100 s, sources S1–S9, Do not use, Before rendering). `episode.json` and `narration.json` are still the `new` starter (it validates with 1 scene). Pandji Pragiwaksono's 4 Nov video is used only for his attributed privacy question in the ending; his Jokowi and motive points are on the Do not use list.
  - **The user wants the research rechecked on 7 Nov before voicing.** Items marked ⚠ have one outlet so far: the AS→SU deletion request (detik only, and it is the hook), the 30 Oct police report, the target list (detik plus Journal ARTA), SU's current post (Kompas "Kepala Divisi TIK" vs CNBC "sebelumnya menjabat"), and Pandji's exact wording. Also check for a Listyo or lawyer statement, a praperadilan filing, a fifth suspect, the motive, and SU's detention.
  - Still to do after the recheck: finish the manifest (hotwizz theme, `HOTWIZZ #03`, 6 scenes, `audio.bed: null`), `narration.json` with `source: "files"`, the scenes, and the end cover card. Also update `episodes/10_ksp/script-short.md` "Do not use": Slamet Uliandi is now an official suspect.
- **HOTWIZZ #03 `hapus` is built and rendered (6 Nov evening):** `out/12-hapus-short.mp4` on this WSL machine is 1080×1920 at 60 fps, 6,260 frames, 104.3 s, -14.0 LUFS / -1.0 dBTP, with no bed (the user adds a TikTok sound). Lint 0 errors. The caption is `out/caption/12-hapus-caption.txt`. **Posted on 6 Nov at about 18:00 WIB** (not 7 Nov), after a clean news check at 17:53: no fifth suspect and no statement from Listyo or his lawyer. It had 63 views shortly after posting, then 77 and 207 by the evening (passed the ~200 test threshold). It is now in `out/uploaded/` on this machine. The user was advised to add an instrumental, low (10–15%) TikTok sound with no speech.
  - **Research recheck (done on the afternoon of 6 Nov, not 7 Nov):**
    - Confirmed: Kompas and CNN confirm the AS→SU deletion request and that Slamet is the *former* Kadiv TIK (the script now says "mantan"). Kompas confirms the target list. Neither Listyo nor his lawyer has made a statement (only Ahrie's lawyer, Krisna Murti).
    - Dropped: the 30 Oct police report (detik only). `hapus-1` now says the deletion happened "di lingkungan Polri" (Kompas and CNN).
    - On Do not use: Okezone's "Bareskrim dalami pasal makar" (a reporter's paraphrase, one outlet), and Pandji's quote (the user dropped it). `penutup-0` is now a neutral privacy question.
  - **Voice:** all 12 Cartesia clips (Intan, sonic-3.6, id-ID) are committed in `voice-lines/`, and narration is `source: "files"`. Alignment worked on WSL (the pipeline doesn't hit the PyAV path error) and gives 103.3 s. Every script word resolves as an anchor. Pace is about 5.0–6.2 syllables/s; `hapus-1` is fastest and `belum-1` slowest; the user accepted it. The `penutup` section ends with `after: 1.6` for the cover card.
  - **Scenes:** written by six Sonnet scene agents (brief in the session scratchpad, not kept), then reviewed by the coordinator in stills. Fixes:
    - `penutup` end-card text overlapped and was relaid as a flex column.
    - The `hook` SFX were on track 10, which collided with the voice; they were moved to 16–18.
    - The `belum` footer date was changed to 6 Nov.
    - Frame 0 shows "TERSANGKA KE-4 · IZINKAN HAPUS SADAPAN?". The title-only cover card is in `penutup`.
  - **Photos (user's choice, with a known risk):** all four suspects have photos with the same 450×600 crop and grade, and on-screen credits in `hook`, `siapa` and `belum`. Listyo is public domain (BPMI Setpres) and Ahrie is CC BY-SA (both from #02). **Eko Hadi Santoso and Slamet Uliandi** come from Commons files uploaded on 6 Nov by an "unknown author" with the credit "CNN Indonesia", labelled CC BY-SA 4.0. They are probably press photos with a doubtful licence. The user was warned of the copyright risk and chose to use them. If Commons deletes them or a claim arrives, switch all four back to silhouettes (equal treatment).
  - **Validator gotcha:** `src/config/validate.mjs` rejects a `src="${...}"` attribute ("unsupported resource path"). For photos picked from an array, keep the literal `public/...` strings in the array and write `src=${JSON.stringify(x)}` (see `belum.html`).
- **HOTWIZZ #04 new lead (researched 6 Nov evening; recommended over Jokowi, which moves to #05 after the 11–12 Nov hearings): TNI AL troops to Jakarta.** Angle: "20 ribu prajurit ke Jakarta: ini yang resmi, ini yang belum jelas". Nothing built yet.
  - **Usable (2+ outlets):** the deployment is real (Kadispenal Laksma Tunggul: "informasi tentang pengerahan personel TNI AL itu benar"; Antara, CNA). Kapuspen Mayjen Muhammad Nas: "hal yang biasa dilakukan TNI untuk kesiapsiagaan" and "Ga perlu dikait-kaitkan dengan isu apapun" (Liputan6, Suara). The total of 20,980 personnel (2,100 already in Jakarta, 5,740 brought in from outside, 13,140 on standby at base) and telegram STR/96/2026 dated 2 Nov come only from media narration (CNA, Langit7, Suara, Metro TV); no named official confirmed the number, and Nas and Panglima Agus both declined. Gubernur Pramono denies Siaga 1: "kalau ada siaga satu pasti saya dikoordinasikan" (CNA, Langit7). Dave Laksono, Wakil Ketua Komisi I: don't jump to conclusions (Suara, Liputan6). Mensesneg Prasetyo Hadi on 4 Nov said the wiretap case "mengarah ke perbuatan makar" (Antara; Tempo headline); he did not mention troops.
  - **Single source, find a second or drop:** a TNI AL exercise in Banten (Tanjung Burung, Tanjung Pasir, Rancecet; CNA only, unattributed). Deng Ical (Komisi I, PKB): a troop-deployment simulation reported to Komisi I about 6 months ago, "sudah yang ketiga", 200,000 in August (Journalist Independent only). Panglima listing "makar" among human-made threats (Kumparan only, not Jakarta-specific).
  - **Do not use:** "3 jenderal polisi ditangkap" (Sindonews's foreign-media headline; wrong, four suspects were named, not arrested). Jakarta at "Siaga 1" (social media rumour, denied). Any claim that the troops are linked to the wiretap case. Note the conflict: CNA, Antara and Langit7 describe actual movement, while Deng Ical calls it a simulation; say "masih simpang siur".
  - **Risk:** the most sensitive topic so far. No coup speculation; separate the official facts, the official reasons, the denied rumours and the open questions. Next step: find second sources for Deng Ical and the Banten exercise, then draft the script.
- **HOTWIZZ #04 candidate: the Jokowi diploma cases** (researched 6 Nov; nothing built yet). On 5 Nov at PN Jakarta Timur, Jokowi testified in two criminal defamation/fitnah trials (defendants Roy Suryo, and dr. Tifauzia Tyassuma "dr. Tifa"). He showed his original UGM S1 diploma in court for the first time, plus his SD–S1 diplomas, skripsi and transcript (Kompas, detik, CNBC, ANTARA). Roy rejected all of the testimony and asked for a Polri forensic re-examination (CNN Indonesia). tirto lists Jokowi's "lupa" answers. In the dr. Tifa hearing, the judge limited his examination to 2 hours and refused the defence's request to postpone over the Puslabfor report on the diploma; that report exists, so find its content before scripting. **Dates:** 11 Nov, interim ruling (putusan sela) in Bonatua Silalahi's civil suit over the diploma's legalisation (PN Jakarta Pusat, 395/Pdt.G/2026, via e-court; CNN Indonesia, Okezone). 12 Nov 09:00, the dr. Tifa trial continues with Jokowi's aide AKBP Syarif Muhammad Fitriansyah and Aiman Witjaksono as witnesses (detik). Roy Suryo's next hearing date was not found. An ANTARA Kupang headline says dr. Tifa's eksepsi was granted and the trial stopped; it is undated in the results and contradicts the 5 Nov hearing, so check it before use. **Plan:** post #04 on 11 Nov, hooked on the putusan sela, or 8 Nov at the earliest. **Neutrality:** Roy and dr. Tifa are terdakwa, not convicted. Never say the diploma is "proven" genuine or fake. Jokowi's testimony and the defence's rejection get equal time and equal card size. Use no court footage or press photos.
- **Voice for #03 is Cartesia** (voice "Intan", model sonic-3.6, `id-ID`, 44.1 kHz, speed 1.0, emotion cleared). The first test was the whole script in one 112 s file with the `hook-0`… labels pasted in, so the labels were read aloud ("siapa negatif satu"); it can't be used. The user will regenerate **12 single-line clips** named `hook-0` … `penutup-1` into `episodes/12_hapus/voice-lines/`. The Indonesian is natural, and the pace is 5.6–6.4 syllables/s on the lines measured (even, similar to Supertonic). By Whisper: Brigjen came out English ("brick jen"), and Bareskrim, Dirtipidsiber, pascastroke, Irjen, Ahrie and praduga need respellings. TIK reads correctly as "Te-i-ka".
- **First 4 Cartesia clips done (6 Nov afternoon):** `siapa-1`, `siapa-2`, `belum-0` and `penutup-1` are committed in `episodes/12_hapus/voice-lines/` (.wav, 44.1 kHz mono, about -18.5 LUFS, no lead or tail silence). The pace is 5.53–5.75 syllables/s (3.9% spread). The user accepted them as they are, although Whisper heard "Bareskrim" as "bare skrim", "Brigjen" as "Brig" (`siapa-1`) and "Slamet" as "selamat" (`siapa-2`). When aligning, don't put scene cues on those words; use "Suhermanto" or "gelar perkara". Script wording changed to match the clips: `siapa-1` now says "Direktur Direktorat Tindak Pidana Siber" (not "Dirtipidsiber"), and `siapa-2` says "pasca stroke". **The other 8 clips** (`hook-0`, `siapa-0`, `hapus-0/1`, `sasaran-0/1`, `belum-1`, `penutup-0`) wait for the 7 Nov recheck. Cartesia's pronunciation dictionary format is a JSON array of `{ "text", "pronunciation": "<<IPA|separated|by|bars>>" }`. The user's uploaded `pronun.json` used an older `alias` format and may not have applied.
- On this WSL `.venv`, faster-whisper can't open a file path (`av.open() got an unexpected keyword argument 'metadata_errors'`, a PyAV version mismatch). Passing 16 kHz float audio decoded by ffmpeg works. Check whether `voice` in files mode hits the same error before relying on it here.

**Changed on 5 Nov 2026 evening (Windows machine):**
- **06 `emas` rewritten in KSP pacing and rendered at 60 fps** (`out/06-emas-short.mp4` on this machine only: 1080×1920, 60 fps, 8,034 frames, 133.9 s, -14.0 LUFS, **-0.1 dBTP** — above the -1 target, listen for distortion). Ready for 7 Nov.
  - Hook is one Nisa line ("Emas yang katanya paling aman sudah turun hampir dua puluh persen dari rekor Januari… Masih yakin emas itu aman?"); Beni's hook line and cast entry were removed and the KASUS #06 stamp moved to "Masih". Every other line is 11–17+ words with no `[pause]`; line counts and scene cue words were kept, so all 101 anchors resolve. Facts unchanged; `script-short.md` matches.
  - "2,5 TAHUN" settled: spoken "lebih dari dua setengah tahun", label "> 2,5 TAHUN" (Aug 2020 → Mar 2023 ≈ 2.6 years).
  - DRIFT/SWEEP background motion in all 7 scenes (same helpers as 07); `video.fps: 60`; the bed loops to the end.
  - Prices are from 30 Oct; recheck the Antam price before posting if wanted.
- **New rules (user, 5 Nov):** (1) frame 0 must show the hook's claim/number — 07's opening still showed the old "GAJI NAIK" payslip; (2) every video ends with a **title-only cover card** over the last ~1 s (outro tail, after the final word) so it can be chosen in TikTok's "Select cover". 06's is the `cover` overlay in `episodes/06_emas/scenes/pelajaran.html` (KASUS stamp, title in Oswald 118 px, key number on a red chip, inside the centred 3:4 crop y 240–1680). Not yet a shared runtime helper.
- **07 `kelas` early numbers (5 Nov evening):** 939 views, about 489 of them TikTok "platform support" bonus views, 13 likes, 0 comments; not shadow-banned. Analytics (watch time, For You share) hadn't appeared yet. `07-kelas-short.mp4` is now in `out/uploaded/` on this machine.
- **VoiceStudio test (local app, OmniVoice backend at `%APPDATA%\OmniVoice`):** its Supertonic 3 engine can't clone (`supports_cloning = False`), so the "Test female" profile came out male; full OmniVoice needs ~6 GB VRAM and timed out on this laptop's 2 GB MX250. Use the OmniVoice GGUF engine or a stronger machine. The user then made one WAV per character; they were split by Whisper word timings into `episodes/06_emas/voice-lines/<section>-<i>.mp3` (16 files, committed). With `narration.source: "files"` they align (122.3 s, all cues resolve) but are faster/less even than Supertonic (6.5 vs 5.9 syl/s). **Known problems:** `pelajaran-0` (Muklis's last line) is cut off mid-"OJK" — needs a re-take; Whisper heard "emas" as "mas" three times in Muklis's file; Beni says "jawaban" not "jawabanmu". The committed narration stays `source: "supertonic"` (matches the rendered master); switch to `files` only to test the recordings, and render that test to a different filename first so the Supertonic master isn't overwritten.
- Cartesia (cloud TTS) was discussed as the hardware-free option; Indonesian support is unconfirmed, cloning likely needs the Pro plan, and the free tier is non-commercial.

**Changed on 5 Nov 2026 (WSL machine, no code changes):**
- **07 `kelas` was posted the morning of 5 Nov** and reached about 900 views within hours. The user hasn't yet checked how long viewers watch or whether views come from the For You page. Ask for both before 06 goes up, to judge whether the 60 fps KSP format should become standard.
- **06 Emas stays on 7 Nov** (advised not to post early while 07 is still climbing). Done the evening of 5 Nov: re-rendered with the KSP pacing, 60 fps, looping bed and the "> 2,5 TAHUN" label (see above). 06 exists only on the Windows machine's `out/`.
- **Listyo check (5 Nov): no hard development, no HOTWIZZ #03.** Since #02: Yusril said there was "keinginan melumpuhkan Presiden" (Kompas, 4 Nov 15:36). That is a minister's reading; police still haven't stated a motive, so "motif belum diungkap" holds if it's attributed to police. Liputan6 alone reports that politicians, journalists and businesspeople were also tapped, so leave it out until a second outlet confirms it. "SU" is a witness, not a suspect. Nothing yet from Listyo or a lawyer, no praperadilan filing, no new suspects.
- **Trending research (5 Nov) for the next KASUS (#10):** recommended **PPN 11% on sanitary pads** (viral since 25 Oct; DJP says it isn't a "menstruation tax"; the DPR and Komnas Perempuan are pushing for an exemption). Other candidates: Q3-2026 GDP (BPS, 5 Nov 11.00 WIB; consensus 5.20%), the rupiah strengthening to about Rp18.070. Rejected: the foaming-tea protest story (names a brand, BPOM results pending) and "Prabowo Tidak Sendiri" (one-sided politics).
- **Cartesia voice clone (exploring):** the user is setting up a voice clone on cartesia.ai (Models → Voices → Clone; whether clones speak Indonesian is unconfirmed). There's no integration yet; to try it, use files mode (`voice-lines/<section>-<i>.mp3|wav`, narration source `files`). A direct API provider would need a change in `tools/voice/generate.py`. The current TTS is Supertonic 1.3.1 (M1 Muklis, F2 Nisa, M4 Beni), with faster-whisper 1.2.1 for alignment.
- (Resolved 6 Nov: this WSL `out/` now has `out/uploaded/` holding 06, 09 and 10.)

**Changed on 4 Nov 2026 (WSL machine):**
- New channel line **HotWizz** (breaking news, category `Berita`, theme `config/themes/hotwizz.json`, single narrator Nisa / `wec`, Supertonic F2, speed 1, range 1.4). Case ids are `HOTWIZZ #NN`, not KASUS.
  - **#01 `sadap`** (ep 09): "Eks Kapolri Ditahan: Diduga Sadap Presiden", 130.0 s. Published; passed 40k views.
  - **#02 `ksp`** (ep 10): "Listyo Dicopot dari KSP: Sadapannya ke Mana?", 123.8 s, -14.0 LUFS / -1.0 dBTP. Facts rechecked about 15:00 WIB on 4 Nov. Published on 4 Nov.
  - Captions are in `out/caption/<NN>-<id>-caption.txt` (git-ignored): sources by outlet and date, no URLs, photo credits, hashtags `#HotWizz #listyosigitprabowo #fyp #trending #polri`.
- **Neutrality rules for HotWizz** (see each `script-short.md`): every person is "tersangka" with praduga tak bersalah; equal card and photo treatment for both political sides; contested readings are attributed (e.g. Istana's "mengarah ke makar" beside Yusril's "pasal makar tidak digunakan"); a claim needs two outlets or it is dropped. Photos are Wikimedia Commons (public domain or CC BY-SA, credited); use a silhouette when none is found.
- **Voice pacing rule:** the user wants an even pace, above all in the hook. Supertonic rushes short chunks, so write narration with **no `[pause]` markers**, keep the hook as one chunk, use few commas (full stops and colons are fine). Measure syllables/sec per chunk after `voice` and re-punctuate outliers (ep 10 spread about 3.4%, ep 09 was 13.7%). Verify proper nouns with Whisper; add `say` entries (ep 10 uses `Letjen`→`let-jen`, `update`→`apdet`, `Nasution`→`nasutiyon`).
- **No baked music for HotWizz:** ep 10 sets `audio.bed: null`; the user adds a TikTok sound at upload. If they link a TikTok sound, check whether it is a "suara asli" with speech before using it.
- **Theme watermark:** `runtime.watermark` in a theme (src, opacity, width, pulse {period, scale, glow}) draws one big centred logo on every scene via `C.watermark` in `src/runtime/f1/cine.js` (lighten blend, sine pulse from the frame). Validated in `src/config/validate.mjs`; test in `tests/engine.test.mjs` (21/21 pass). HotWizz uses the text-only logo `assets/shared/brand/hotwizz-logo.svg`. It is theme-wide, so re-rendering ep 09 would now include it.
- `master.mjs` now converts voice and bed to stereo fltp before mixing the bed (since ep 09).
- On WSL, render with `node scripts/motion.mjs render <id> -- --no-low-memory-mode --workers 2` (screenshot capture is slow otherwise).

**Changed on the Windows machine (2–4 Nov 2026):**
- **Episode 11 `diskon`** ("Diskon 11.11: Hemat atau Boros?", KASUS #09) is rendered: `out/11-diskon-short.mp4`, 84.2 s, -14.0 LUFS / -0.8 dBTP, lint 0 errors. Its caption is `out/caption/11-diskon.txt`. Publish before 11 Nov; the promo terms it cites run until 12 Nov. It was first numbered 09 and was renumbered to 11 to avoid colliding with `09_sadap`.
  - **Editorial rules:** no bank, marketplace, shop or brand appears on screen, and marketplaces read "e-commerce" everywhere. The cart is a labelled simulation. 11.11 is not Harbolnas (10–16 Dec 2026). The caption still names BRI as the source of the example promo terms; the user hasn't said whether to change it to "promo bank".
- **TikTok took down KASUS 05 (judol)** for a Community Guidelines violation. The automated appeal was rejected. Rule from now on: censor sensitive words in captions, hashtags and on-screen text (`j*dol`, `j*di`, `pinj*l`), and never open a video, cover or caption with a sales pitch for a harmful product. Do not re-upload 05; a reworked version can go up after the strike expires (around early Feb 2027).
- **Upload status and plan (user, 4 Nov; updated 5 Nov):** 01–04, 07 (posted the morning of 5 Nov), 09 and 10 are on TikTok (09 and 10 passed 100k views); 05 was removed. Plan: 06 Emas was posted on 6 Nov (moved up from 7 Nov), 9 Nov 11 Diskon (recheck its promo terms on 8–9 Nov). Hold 08 until it is fixed. HOTWIZZ #03 only on a hard development; the 4 Nov evening check found commentary only.
- **07 `kelas` rewritten in KSP pacing and re-rendered** (`out/07-kelas-short.mp4`, 117.6 s, -14.1 LUFS; the old master is at `.cache/backup/07-kelas-short.before-ksp-pacing.mp4`). The new hook is one Nisa chunk ("Sembilan setengah juta orang turun kelas…"). Beni's lines were lengthened, and Nisa's questions in `siapa` and `kalau` were folded into Muklis's lines; those two scenes' cast lists now have only Muklis, since a cast entry without a matching line blanks the scene. Per-line pace spread fell from 24.8% to 7.7%. Facts are unchanged. Still to check by ear: "informal" and "lalu terus" (Whisper misheard them) and the bed restart at 1:15. The hook art still shows the old payslip; a "9,5 JUTA TURUN KELAS" card was offered.
- **KSP pacing rule applies to KASUS too:** no line under about 12 words, the hook as one chunk, no `[pause]`, few commas, and measure per-line syllables/s after `voice`, aiming for a spread under 10%.
- **Music bed now loops:** `src/pipeline/master.mjs` adds `-stream_loop -1` before the bed input; `atrim` and the 1.5 s fade still cut it to the video length. A synthetic 110 s test kept the bed level at 40–100 s, and `npm test` passes 21/21. Every future bedded render loops; already-posted videos keep the cutoff until re-rendered.
- **07 `kelas` is now 60 fps with background motion** (`out/07-kelas-short.mp4`: 1080×1920, 60 fps, 7,055 frames, 117.6 s, -14.1 LUFS; the 30 fps KSP version is at `.cache/backup/07-kelas-short.30fps-ksp.mp4`). Every scene got two subtle, frame-driven background helpers, DRIFT (bokeh) and SWEEP (light band), at opacity 0.12–0.3, clear of the caption band. Ask the user whether the motion is visible enough on a phone.
- **60 fps is opt-in per episode** (`video.fps: 60`). `validate.mjs` accepts 30 or 60. `build.mjs` keeps all frame↔second maths at `F1.FPS` (30) and writes the episode fps only to the root `data-fps`. Scenes get a fractional `f`, so avoid `f % N` and unrounded `f` indexes. The 30 fps build of `rupiah` was byte-identical before and after the change, and `npm test` passes 22/22. 60 fps renders take about twice as long.
- **`out/` is split by upload status:** `out/` holds finished videos not posted yet (06, 08, 11), and `out/uploaded/` holds posted ones (01–05, 07, 09, 10). On the Windows machine, `07-kelas-short.mp4` still has to be moved to `out/uploaded/` after the 5 Nov post. Renders still write to `out/`; move a video after the user posts it.
- **`CLAUDE.md` rules added:** "commit it" means update HANDOFF.md, commit, then push. There is also a two-laptop rule: pull first, check the highest episode number, and on conflicts compare both versions and show the user before using the work laptop's push as the reference.
- **Fresh renders of 02–07 match the originals:** duration Δ 0.00 s, -14.1 LUFS both, mean SSIM ≥ 0.997, no second below 0.99, 0 ms audio offset. Results are in `out/compare/REPORT.md` with side-by-side frames. 01 was not re-rendered.
- **KASUS captions** for 01–08 are in `out/caption/NN-<id>.txt`: a `KASUS N - Judul` title, a hook line, the sources, the disclaimer and exactly five hashtags starting `#KasusKita #fyp`. HotWizz captions use the laptop's `out/<NN>-<id>-caption.txt` naming.
- **yt-dlp** is installed for the Windows user (Python 3.12, not in `.venv`); run it as `py -3.12 -m yt_dlp`. Use it to pull YouTube subtitles for research, and trace any figure back to its primary source.
- **YouTube plans (not implemented):** [docs/youtube-longform-design.md](docs/youtube-longform-design.md) adds a 16:9 format; [docs/youtube-compilation-design.md](docs/youtube-compilation-design.md) plans one video combining the eight KASUS shorts, inspired by a format study of two reference videos. Both need user decisions first.

**Changed earlier (1 Nov 2026, Windows machine):**

**Changed this session (1 Nov 2026):**
- Episode folders are `episodes/<NN>_<id>/` (e.g. `01_inflasi`). The loader checks the prefix against the manifest `number`; commands, caches and outputs still use the bare id. `new` creates prefixed folders. Voice caches are path-independent and stayed valid.
- Finished videos go straight into `out/` (no `result/` subfolder). Mastering now stages its temp file beside the raw render in `.cache/build/<id>/`, so `out/` only ever holds finished files.
- `out/` is synced by **Google Drive for Desktop** (Computers › My Computer › out). Every render uploads automatically; don't put scratch files in `out/`.
- The ideas board is `content_idea/PIPELINE.md` (now in Bahasa Indonesia, with a fact audit of ideas 1–10 and four new ideas #11–14).
- **Browser rendering works on this machine.** `stills` and a full mastered `render` succeeded for `ump`; the earlier loopback denial was an environment limit of the previous host.

Read [CLAUDE.md](CLAUDE.md), the **Claude** routing section of [ai-routing.md](ai-routing.md), and [docs/refactor-report.md](docs/refactor-report.md) before continuing. The report records actual delegated work, verification, and limitations. [docs/refactor-design.md](docs/refactor-design.md) describes shared interfaces; [README.md](README.md) is the operating guide. Codex model names and switching instructions do not apply to Claude.

| Responsibility | Authoritative location |
|---|---|
| CLI and dependencies | `scripts/motion.mjs`, root `package.json` / `package-lock.json`, root `.venv`, `requirements-lock.txt` |
| Episode metadata, narration, citations, unique artwork | `episodes/<NN>_<id>/episode.json`, `narration.json`, `script-short.md`, `scenes/`, optional `assets/` |
| Configuration and speaker defaults | `src/config/`, `config/defaults.json`, `config/speakers.json`, optional `config/themes/` |
| Shared F1 drawing/timing and scene templates | `src/runtime/`, `src/templates/` |
| Build, voice/cache, storage, mastering | `src/pipeline/`, `tools/voice/` |
| Shared fonts, sound, cast, music | `assets/shared/` |
| Disposable served projects and snapshots | `.cache/build/<id>/`, `.cache/stills/<id>/` |
| Preserved speech and migration recovery | `.cache/voice/`, `.cache/migration-baseline/` |
| Finished mastered videos | `out/<NN>-<id>-short.mp4` (not uploaded yet), `out/uploaded/` (posted) |

The active IDs are `inflasi`, `rupiah`, `ihsg`, `paylater`, `judol`, `emas`, `kelas`, `ump`, `sadap`, `ksp`, `diskon`, `hapus`, `krl`, and `kerja`, each in an `episodes/<NN>_<id>/` folder (e.g. `episodes/01_inflasi/`); commands still take the bare id. Category is manifest metadata, not a parent directory. The old `out/Ekonomi_keuangan/` application sources and duplicate installations have been retired and the folder is gone: its four historical renders and `inflasi/debug.log` now live under `.cache/migration-baseline/legacy-out/Ekonomi_keuangan/`, and the ideas board moved to `content_idea/PIPELINE.md`.

Keep HyperFrames pinned to **0.8.210** and preserve the HTML/GSAP/F1 stack. Generated projects include local GSAP and referenced assets within the served root. Edit authored source and rebuild; do not patch generated HTML or staged assets. New episodes need configuration, narration, and unique artwork, without copied engines or separate dependency installations.

## Next actions for Claude

1. Run `git status --short` and read the current task before editing. The migration baseline's status snapshot is historical; do not reset or clean the current tree.
2. **13 `krl` (KASUS #10) was posted ~12:00 WIB on 7 Nov with Cartesia voices; ask for its numbers. HOTWIZZ #03 (`hapus`, episode 12) was posted on the evening of 6 Nov.** Ask for its numbers, and for 06's watch time, completion rate, For You share and first-3-second drop-off. Use them to decide whether 60 fps and the longer length help. **HotWizz follow-ups in general:** if the Listyo case moves (motive, new suspects, Listyo's statement, charges changed), a #03 follows the same pattern: send the script first, recheck news just before building, rebuild facts table S1–Sn in `script-short.md`. Check `episodes/10_ksp/script-short.md` "Do not use" before reusing any claim.
3. **Music bed cutoff: fixed in `master.mjs` (4 Nov).** Existing masters made before the fix still lose music after 75 s: 03–06, 08, 09 and 11. Re-render a video only when the user asks; listen for an audible restart at the loop point (75 s) and add a crossfade if needed.
4. **Episode 11 `diskon` (KASUS #09) is done** (see above). If the user changes anything, rebuild from `episodes/11_diskon/`. It was rendered before the bed-loop fix, so its music stops at 75 s; re-render it before 9 Nov if the user wants music to the end.
5. **UMP (08) fixes before publishing:** the board's audit asks to separate the regional minimum wage from an individual raise. The hook currently goes from "UMP naik 8%" to Nisa's "Gaji naik delapan persen…"; adjust the hook and add one line that UMP is a minimum, then regenerate voice and re-render. Also swap in October inflation (BPS release 2 Nov) or the official UMP 2027 figure if available; `episodes/08_ump/script-short.md` "Before rendering" lists every number to recompute.
6. **IHSG (03) is already on TikTok:** MSCI's 15 Oct 2026 consultation (Emerging → Standalone, decision by end of June 2027) is a proposal, not a downgrade; update the script context (board idea 2).
7. Fresh-render fidelity of 02–07 is verified (see above). Only 01 (inflasi, `legacy-inflasi` profile) remains to re-render and compare the same way. Back up `out/01-inflasi-short.mp4` first, because `render` overwrites it.
8. **YouTube:** once the user settles the open decisions in the two YouTube design docs, start Phase 1 (format contract) as routed there.
9. For new production work, use the root `new` command, then edit the manifest, narration, sources, and custom scenes. Never recreate per-episode dependencies, voice tools, or shared asset libraries.
10. Keep editorial approval for episodes 05–11 separate from technical approval. Preserve the review notes below.
11. **Refactor v2 (9 Nov, WSL, not committed):** read `docs/refactor-v2/results.md` before any render, commit or Windows voice run. It lists what changed, the commands actually run, and the blocked checks (01–08 unverified; Windows not run).

Use the CLI's scoped dry run for routine cleanup. Never delete all of `.cache/`: it also contains imported speech and archived copies of retired untracked source.

## Finished episodes and outputs

Eleven mastered outputs exist, all on the Windows machine (synced to Google Drive). Unposted: 08 and 11 in `out/`. Posted: the rest, in `out/uploaded/` (05 was removed by TikTok). This WSL checkout has 08 and 11 in `out/` and 06, 09 and 10 in `out/uploaded/`:

| File | Episode | Length |
|---|---|---:|
| `01-inflasi-short.mp4` | Kenapa Harga Nasi Goreng Naik Terus? | 71.5 s |
| `02-rupiah-short.mp4` | Rupiah Tembus Rp18.000 (KASUS #02) | 59.3 s |
| `03-ihsg-short.mp4` | IHSG Anjlok 10% Sehari: Apa Itu MSCI? (KASUS #03) | 97.2 s |
| `04-paylater-short.mp4` | Paylater: Gratis Bunga atau Jebakan? (KASUS #04) | 99.3 s |
| `05-judol-short.mp4` | Judol Lewat QRIS (KASUS #05) | 94.8 s |
| `06-emas-short.mp4` | Emas Katanya Aman, Kok Turun 20%? (KASUS #06), 60 fps KSP pacing (5 Nov) | 133.9 s |
| `07-kelas-short.mp4` | Kelas Menengah Hilang ke Mana? (KASUS #07) | 99.4 s |
| `08-ump-short.mp4` | Gaji Naik 8%, Kok Tetap Kurang? (KASUS #08) | 101.8 s |
| `09-sadap-short.mp4` | Eks Kapolri Ditahan: Diduga Sadap Presiden (HOTWIZZ #01) | 130.0 s |
| `10-ksp-short.mp4` | Listyo Dicopot dari KSP: Sadapannya ke Mana? (HOTWIZZ #02) | 123.8 s |
| `11-diskon-short.mp4` | Diskon 11.11: Hemat atau Boros? (KASUS #09), Windows machine only | 84.2 s |

Episodes 03–08 were made 80–100 seconds long at the user's request (08 runs slightly over; cut one Muklis line if needed). 01–07 predate the refactor; on the previous host their re-render attempts failed at the loopback page, so those files are the original masters. 08 is the first fresh render from the shared pipeline: 1080×1920, 30 fps, -14.0 LUFS, -0.8 dBTP true peak (slightly over the -1 target after AAC encoding).

## Review and editorial notes

**Review of episodes 05–08 is still pending.**

- **UMP (08):** Nisa leads (about two thirds of the words, at the user's request); Muklis adds facts and the OJK-seminar quote; Beni asks. The 8% raise is a labelled simulation inside the union's 7,5–9,5% proposal; "≈ 4,7%" uses simple subtraction (exact 4,57%) and is labelled "perkiraan sederhana". Every on-screen figure has a source line. Scenes were written by seven Sonnet scene agents (one per scene, using the matching `07_kelas` scene as reference) and corrected over three rounds of stills; captions sit at roughly y 1480–1650, so keep scene art out of that band.

- **Judol:** no site, game, or app is named; the loss example is labeled “simulasi ilustrasi, asumsi RTP 90%”; Healing119, 119 ext. 8 stays on the end card; counters show “Rp-” until the number is spoken.
- **Emas:** settled 5 Nov: spoken "lebih dari dua setengah tahun", label "> 2,5 TAHUN". No purchase-tax rate is stated because sources disagree.
- **Kelas:** 2025 figures are labeled “data BPS, diolah Mandiri Institute”; the savings scene shows both the falling average balance and LPS's counterpoint that totals still grow.

Before publishing, include the full sources list from each episode's `script-short.md` in its description. The IHSG episode should be published before the MSCI review on 11 Nov 2026.

## Current architecture and commands

There is one root Node installation, one root Python environment, and one shared runtime. Episode authoring is in `episodes/<NN>_<id>/`; manifests live in `episode.json`; narration is `narration.json`; scene files are under `scenes/`. `src/config/` loads and validates episode manifests, `src/runtime/` holds the shared drawing and timing code, `src/templates/` provides shared templates, and `src/pipeline/` builds, stages assets, prepares voice, and masters output. The `scripts/motion.mjs` CLI is the entry point. See `docs/refactor-design.md` for contracts.

From the repository root, the workflow is:

1. `node scripts/motion.mjs validate <id>`
2. `node scripts/motion.mjs voice <id>` to generate or reuse voice when needed (`--force` explicitly regenerates)
3. `node scripts/motion.mjs sync <id>` (requires a valid voice cache; never synthesizes)
4. `node scripts/motion.mjs preview <id>`, `lint <id>`, and `stills <id> all` for review
5. `node scripts/motion.mjs render <id>` for a fresh mastered output at `out/<NN>-<id>-short.mp4`

`voice` prepares or reuses speech; title-only or unrelated visual changes do not require regeneration. `render` ensures missing or stale voice is generated/reused automatically before building. `sync`, `preview`, `stills`, `lint`, and `check` require a valid voice cache and never synthesize. For files mode, episode recordings go under `episodes/<NN>_<id>/voice-lines/`. Use the root CLI and environments; retirement of the old per-episode applications is complete.

Examples (the `new` command is illustrative; it would create `episodes/12_contoh/`):

```powershell
node scripts/motion.mjs new contoh --title "Judul video" --category Ekonomi_keuangan --number 12
node scripts/motion.mjs validate --all
node scripts/motion.mjs preview inflasi
node scripts/motion.mjs stills inflasi --at 1,10,30
node scripts/motion.mjs check inflasi
node scripts/motion.mjs render --all
node scripts/motion.mjs clean inflasi --dry-run
```

Episode manifests currently validate a fixed 1080×1920, 30 fps format and runtime profile `modern` or `legacy-inflasi`. Category is descriptive and does not filter the episode list. A named theme file under `config/themes/` can set supported runtime/case/audio/voice defaults; arbitrary palettes are not configurable. Output names derive from episode number and id. `out/` contains finished mastered videos only; diagnostics go to `.cache/stills/<id>/`.

## Compatibility rules future changes must preserve

- Inflasi retains `legacy-inflasi` cinematic behavior and four-word original captions. Other episodes retain six-word dark-box captions and modern cinematic behavior. Case numbers and progress counts come from configuration, not episode-name branches in shared code.
- Preserve original narration, `say` pronunciation replacements, speaker speed/pitch range, pauses, holds, section tails, word anchors, lip-sync, camera cues, and SFX timing. Captions display original text, not `say`. Speaker IDs `mog` / `wec` / `bog` remain compatible with Muklis / Nisa / Beni.
- Explicit authored speaker definitions are authoritative, including omitted optional fields. Do not inject modern pitch-range defaults into inflasi. Narration section order must agree with scene order.
- Inflasi's original mastering has no music bed. Later episodes retain their configured bed and processing. Mastering uses two-pass -14 LUFS / -1 dBTP processing on a fresh raw render, then publishes atomically. Do not master an already-mastered output again.
- Timing evaluation uses a fresh context per episode. Keep state isolated and animations deterministic from the timeline/frame; avoid wall-clock timers, CSS animations, and unseeded randomness.
- Declare dynamically referenced assets in the manifest's `assets` list; literal references are discovered during staging. Custom HTML/JS scenes preserve distinctive artwork; the shared `title-card` template supports new scenes without engine edits.
- Respect dependency-aware voice/alignment keys, atomic writes, and episode locks. Serialize expensive generation/rendering unless resources justify concurrency. Cleanup preserves voice caches and final videos; `--target voice` is rejected.

## Setup and environment verification

On a fresh checkout, install once at the repository root. FFmpeg and ffprobe must also be available on `PATH` for audio decoding, mastering, and media inspection.

```powershell
npm ci
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements-lock.txt
```

A fresh `npm ci` was attempted but could not complete offline in this environment. The exact already-installed root Node dependencies were reused. Python 3.12 `pip check` passed. The first voice run may need to download Supertonic/Whisper model data.

## Verification limits

**Passed:** clean builds followed by sync succeeded for all seven episodes; all seven HyperFrames lint checks passed with zero errors. Final source verification covered 7 episodes, 119 outputs, and 361 asset maps. Twenty integrated tests passed (21 since the watermark test, 4 Nov) (4 retirement, 6 engine, 6 migration, 4 voice). Legacy retirement is complete; see `docs/refactor-retirement.json` for its measured scope.

**Update (1 Nov 2026, this machine):** `stills` and a full mastered `render` work here; episode 08 was rendered successfully. Lint for 08 reports 0 errors (one caption-density warning, same as the others). The blocked result below applies to the previous host and to the seven original episodes, which have not yet been re-rendered.

**Blocked (previous host):** all seven raw render attempts failed with status 1 at the denied local HyperFrames loopback page (`net::ERR_NETWORK_ACCESS_DENIED`). No fresh full videos were produced, and SHA-256 checks confirmed the seven existing mastered outputs were unchanged. These are not render/fidelity passes. The independent master smoke check ran two synthetic 8-second audio trials to the -14 LUFS target and confirmed a copied video stream was unchanged; this does not establish full episode output equivalence.

The migration archive contains 583 entries, passed CRC validation, and is 35,912,040 bytes. Legacy retirement removed 106 paths containing 73,875 files (3,359,383,760 gross payload bytes). Seven interpreter stubs (224 files, 21,264,875 bytes total) are preserved under `.cache/migration-baseline/environments/<episode>/`; the 721 imported voice files, four old renders, `inflasi/debug.log`, archive, and seven final output videos remain preserved. Gross payload size is not a net free-space measurement.

The reconciled baseline inventory is in `docs/refactor-inventory.json`; its preserved raw broad audit is `.cache/migration-baseline/inventory-full.json`. Comparable logical production workspace bytes fell from 3.87 GB to 1.33 GB, a net reduction of 2.54 GB (about 2.37 GiB); exact measurement scope and byte counts are in `docs/refactor-disk-usage.json`. Baseline snapshots and recovery material are in `.cache/migration-baseline/`. Legacy app engines and duplicate dependencies have been retired after verification. Keep the source archive, imported speech caches, environment stubs, four old episode renders, and `inflasi/debug.log`; the coordinator preserved these for recovery. Existing modified and untracked working-tree files are intentional work and must not be reset or removed.

## Migration recovery and regression checks

Original source is archived in `.cache/migration-baseline/legacy-source.zip`, with hashes in `source-hashes.json`. Baseline drawing data, video metadata, and captured frames live beside it. Recover into a separate directory and inspect before restoring files over current authored content. Restoring interpreter stubs alone does not reconstruct removed dependencies.

`node scripts/migrate-episodes.mjs --verify` checks the migration receipt/archive after retirement; normal migration requires original sources to be restored first. `node scripts/verify-migration.mjs` compared shared behavior with captured baselines, but it reads the retired `out/Ekonomi_keuangan/` sources and bare `episodes/<id>/` folders, so it no longer runs as-is; treat its recorded results in `docs/` as the evidence. Do not rerun one-time retirement or overwrite baselines during routine authoring. Use `npm test` for the integrated regression suite.

Procedural comparisons matched 4,155 HTML/SVG frame samples across all 46 scenes; independent review also matched 2,932 caption GSAP operations and caption markup/styles. Original section audio and imported legacy cache files were hash-checked. These checks establish source/timeline preservation, not pixel equivalence from fresh browser renders. See `docs/refactor-fidelity.json`, `docs/refactor-architecture-review.md`, and `docs/refactor-safety-review.md` for evidence.

Fresh online installation and Linux/WSL execution have not been verified. Browser loopback denial and the HyperFrames history-write permission error remain environment limitations; do not upgrade the stack or claim successful full renders to bypass that evidence. Ignoring generated files does not untrack files already in Git.

## Earlier production notes retained

- The previous handoff recorded no commit since `43d6376`; its detailed captured working-tree state is preserved in `.cache/migration-baseline/git-status.txt`. That snapshot predates the shared-pipeline refactor and is not a statement of the current tree.
- The earlier question about whether to ignore `out/` is resolved in the current root `.gitignore`. The four legacy per-episode renders remain preserved after retirement.
- The prior `PIPELINE.md` (now `content_idea/PIPELINE.md`) status said cases #2–#6 were still marked “in production” pending approval to change their board state. That editorial update remains a separate user-review decision.
- An audio pass was proposed but not started: Openverse was available for episode-specific SFX and licensed music; the “Real SFX Claude Skill” was not found; the installed Earshot plugin was for Claude Code event sounds rather than video sound effects. If that work resumes, confirm the intended SFX tool before proceeding.
- Remaining ideas on the board: #7 PHK/dana darurat, #9 cabai, #10 BI Rate, and the new #11 Diskon 11.11, #12 biaya QRIS, #13 penyamaran identitas, #14 rumah subsidi. The board's recommended order is 11 → 12 → 13 → 14. The next KASUS case number is #10 (11 `diskon` is #09); HotWizz #03 is episode 12 `hapus` (in progress), so the next free episode number is 13.
- TikTok/Shorts covers: none are made yet. A cover frame can be exported with `stills <id> --at <s>`; a dedicated 1080×1920 cover per episode (title centred for the 3:4 profile crop) was offered but not requested.
