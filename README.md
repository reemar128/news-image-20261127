# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/reemar128/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/reemar128/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Sum up 27 November's world news in one image — a make.fun bounty entry.
One newspaper front page for Friday 27 November 2026: 36 stories, 9 regions,
25+ sources, 16 fields. 13 stories carry drawn vector scenes (3 featured +
10 cards); the rest are a numbered list in reading order, every story with a
named source and a status label. A UTC timeline, a pin map, and a named
DATE CHECK box (stories from other days, with their real dates) complete the
page. Scenes are drawn illustrations, not photographs.

## Run it

```sh
python3 build_image.py
python3 main.py
```

`build_image.py` draws `entry.png` (1024x1024, deterministic — two runs are
byte-identical). `main.py` copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). Python 3.12+
with Pillow; standard library only for `main.py`.

## The 36 stories

1. Ukrainian drones hit missile-fuel plant (Tula) — Kyiv Independent · CONFIRMED
2. Ferry slams into floating dock, 24 hurt (Hong Kong) — SCMP · OFFICIAL
3. Black Friday crowds hit the shops (New York) — AP · CONFIRMED
4. Russia fires 155 drones overnight — Ukrainian Air Force · CONFIRMED
5. NZ hung parliament: Luxon one short — Reuters · OFFICIAL
6. China stocks surge most in 2 years — Reuters · OFFICIAL
7. NZ 246/5 on day one vs India — Reuters · CONFIRMED
8. Steelers crush Broncos 27-5 — Reuters · CONFIRMED
9. Antonelli tops both Qatar practices — Formula1.com · CONFIRMED
10. Italy reach 4th straight Davis Cup final — Reuters · CONFIRMED
11. Israeli strikes kill five in Gaza — AP · REPORTED
12. Cruzeiro edge Fluminense 1-0 — ESPN Brasil · CONFIRMED
13. Nine children brought home from Russia — Kyiv Independent · CONFIRMED
14. EU budget summit collapses — AP · CONFIRMED
15. Wall Street reopens; futures rise — Reuters · CONFIRMED
16. Dollar heads for third monthly gain — Reuters · CONFIRMED
17. Australia sanctions IRGC-linked pair — Reuters · OFFICIAL
18. Korea repatriates six North Koreans — Reuters · OFFICIAL
19. Exam cheating jumps 70% (South Korea) — Yonhap · OFFICIAL
20. China factory profits +20.1% — NBS · OFFICIAL
21. Japan rejects censure motion 124-120 — Kyodo · OFFICIAL
22. O.R. Tambo power outage — ACSA · OFFICIAL
23. France inflation cools to 2.9% — INSEE · OFFICIAL
24. German jobless up; rate steady 6.4% — Reuters · OFFICIAL
25. Obado jailed 25 years for murder — Capital FM · OFFICIAL
26. Wall Street roars: Dow +592 — Barron's · CONFIRMED
27. US trade gap widens to $149.5bn — US Census · OFFICIAL
28. England beat Australia in T20I — ESPNcricinfo · CONFIRMED
29. Phakathi elected eThekwini mayor — ANA · OFFICIAL
30. Eurozone sentiment falls to 95.8 — EU Commission · OFFICIAL
31. Forest beat Chelsea 3-2 — Reuters · CONFIRMED
32. Pakistan Shaheens reach Asia Cup final — ESPNcricinfo · CONFIRMED
33. Werder rescue 3-3 draw; Brest go third — AP · CONFIRMED
34. Zelenskyy: "Putin can't be a friend" — AP · CONFIRMED
35. Mecca pact talks back Saudi defence — AP · CONFIRMED
36. Lebanon seeks UNIFIL stay past mandate — AP · REPORTED

---

<sub>Entered on [make.fun](https://make.fun/?ref=arsk6sc9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
