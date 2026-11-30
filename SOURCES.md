# Sources — 29 November 2026 world news

All facts on the image were checked on 30 November 2026 against these
reports of events that happened, or were first reported, on Sunday
29 November 2026. No news was invented.

- **Spain election** — Reuters, "Spain's PM Sanchez concedes defeat in
  election, EFE reports" (29 Nov 2026): PP 134 seats, Socialists 115,
  Vox 53 of 350; PP + Vox combined absolute majority; Sánchez concedes.
  Also OneTurn day page for 29 Nov 2026.
- **Gulf / Houthi missiles** — Anadolu, "Morning Briefing Nov. 29, 2026":
  Saudi-led coalition intercepted and destroyed three Houthi ballistic
  missiles fired toward Saudi Arabia's Eastern Province and Riyadh.
- **Pakistan troops to Saudi Arabia** — NDTV / SCMP, 29 Nov 2026:
  Pakistan said it will send troops to help Saudi Arabia after the
  Houthi attacks, under the trilateral agreement with Türkiye.
- **Strait of Hormuz mines** — Anadolu morning briefing: an oil tanker
  caught fire after hitting a naval mine in the Strait of Hormuz;
  SCMP: Iran's Revolutionary Guards Navy said two oil tankers struck
  naval mines in the Strait of Hormuz.
- **Ukraine drones** — OneTurn day page for 29 Nov 2026: Russia said it
  shot down 1,246 Ukrainian drones overnight; strikes across Ukraine
  killed at least 10 people, including in Zaporizhzhia, Odesa and
  Kharkiv. Also Reuters: Kremlin says Europe is hindering Ukraine
  peace prospects (Peskov, Sunday).
- **UN rapporteur Albanese** — Anadolu morning briefing: UN special
  rapporteur Francesca Albanese arrived in Mexico City after Costa
  Rica denied her entry.
- **Shenzhou-23** — Reuters, 29 Nov 2026: China's Shenzhou-23
  spacecraft, carrying three astronauts including a Pakistani national,
  undocked from the space station on Sunday and began its journey back
  to Earth (Xinhua).
- **Peru helicopter crash** — Anadolu morning briefing: eight people
  killed when a Peruvian military helicopter crashed in the VRAEM
  region, the pilot the only survivor.
- **Sport footer** — Anadolu: Real Madrid suffered a 2–1 home defeat
  against Deportivo Alavés; Mercedes' George Russell took pole ahead
  of Kimi Antonelli at the Qatar Grand Prix. OneTurn: Marc Márquez
  finished second behind Raúl Fernández at the Valencia Grand Prix,
  his last race.

## How the image was made

`draw_news.py` (Python + Pillow, DejaVu fonts) draws the newspaper-style
front page offline: masthead naming the day, six main stories, a Peru
strip and a sport footer. No photo or downloaded artwork is used; the
pictograms are simple shapes drawn by the script. `main.ts` copies the
resulting `entry.png` (1024×1024, under 1 MiB) to `/output/entry.png`.
