# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/kara93-code/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/kara93-code/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up **Thursday 3 December 2026** — a dense illustrated
broadsheet: 40 stories, 11 regions, 14 fields, every one of them first
reported, or happening, on 3 December 2026 (unless a date is printed on
the story itself). Entry for the make.fun contest
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

## How it runs

`python3 main.py` writes `entry.png` to `$MAKEFUN_OUTPUT_DIR`. The entry
point is stdlib-only (the grader runs bare python:3.13 with no Pillow and
no network): it reads the pre-rendered `assets/entry.png`, validates PNG
magic, IHDR 1024×1024 and the ≤1 MiB limit, then copies the bytes
unchanged (mode 0644). `draw.py` (Pillow, dev machine only) renders the
image; two runs are byte-identical.

## Design plan (written before any code)

**Direction — "Morning Broadsheet, Vote Day".** One newspaper page in hard
black, red and navy on warm newsprint, so the date, the hero lead and the
big numbers read at 300 pixels across. The day is still young at build
time, so the page leads with what Thursday itself decides (the Rajya
Sabha vote, Kim's expected return) and proves the date before it reports:
a black date bar, a navy ticker strip and a DATE CHECK box naming the big
recent stories deliberately left out.

**Palette (6 named hexes):** Newsprint `#F7F3E8`, Ink `#111418`, Signal
Red `#C1121F`, Navy `#0F2A4A`, Ochre `#D98E00`, Slate `#5B6470`.

**Typography (DejaVu):** masthead Serif Bold 44; date bar Sans Bold 24;
ticker Sans Bold 11; hero headline Serif Bold 26; card headlines Sans
Bold 11; source badges Sans Bold 9 caps; stat numbers Sans Bold 22;
grid items Sans 9; DATE CHECK Sans Bold 11; footer Sans 9.

**Layout (1024×1024, no outer border):** masthead + black date bar +
navy ticker; hero (drawn hemicycle + ballot box left, navy lead panel
right with 163-to-pass / 363–166 / 550→850 / 33% figures); map
"WHERE IT HAPPENED" with 12 numbered pins + legend; three rows of four
drawn lead cards, each with region tag, source badge and a checkable
fact; black stat band; red-outlined DATE CHECK; four-column text grid
of 27 more stories; footer with HOW SURE legend.

**One differentiating principle:** no lead without a region, a source
label and a checkable fact, plus a WHY IT MATTERS line on the lead; no
story first reported before 3 Dec anywhere except the DATE CHECK box,
where each excluded story carries its true date.

## The 13 leads

1. **Rajya Sabha votes today** — hero. E-vote on the Constitution (132nd
   Amendment) Bill, Thursday 3 Dec, after a 16-hour debate; 163 of 244
   needed; Modi urges a unanimous vote. Lok Sabha passed it 363–166 on
   1 Dec (labelled). Stakes: Lok Sabha 550→850 seats, 33% women's quota,
   from the 2029 election.
2. **Mauritania boat** — 100+ feared dead off Mauritania (NDTV/BBC,
   first reported 3 Dec 01:10).
3. **Kyiv embassy hit** — German embassy damaged, 24 killed in Russian
   attacks across Ukraine (BBC, 3 Dec 02:39).
4. **Kim heads home** — expected back in Pyongyang Thu 3 Dec; train left
   Beijing Wed afternoon toward Tianjin (South Korea's NIS via Reuters).
5. **UK arrests two over Iran** — held on suspicion of assisting Iran
   (BBC, 3 Dec 05:06).
6. **AAP MLAs quit for BJP** — two more defect ahead of the 2027 Punjab
   polls (The Hindu, 3 Dec 01:38).
7. **Gukesh draws Game 7** — holds Sindarov in Geneva but trails 2.5–4.5
   (India Today, 3 Dec 00:09; the game was played Wednesday).
8. **NASA grows space greens** — strawberries, cucumbers and melons grown
   in chambers mimicking ISS life (Times of India, 3 Dec 00:53).
9. **US court weighs gun bans** — Supreme Court hears state bans on
   assault-style rifles (reported 3 Dec).
10. **UK bans smart glasses** — Parliament bars them on its grounds over
    privacy (reported 3 Dec).
11. **Women's Trophy fixtures out** — 2027 schedule announced; India open
    against England (The Hindu, 3 Dec 03:03).
12. **Brent above $96** — Hormuz shipping fears lift oil (Jagran Josh,
    3 Dec; the LNG tanker strike it follows was 2 Dec — labelled).
13. **Sensex −852** — down 852 to 83,630, Nifty 25,670, second day down
    (Jagran Josh, 3 Dec).

## DATE AUDIT (mandatory)

Every lead and every grid item was checked against its first-reported
date. Nothing on this page was first reported before Thursday 3 December
2026, except the stories named in the DATE CHECK box, which are
explicitly labelled as excluded, and the three stories whose own labels
print their true date (Lok Sabha 1 Dec in the hero panel; Hormuz tanker
2 Dec in lead 12; Epstein bill Senate passage 2 Dec in grid 40).

### The 13 leads — source + first-reported time

| # | Lead | Source | First reported |
|---|------|--------|----------------|
| 1 | Rajya Sabha votes today | Rajya Sabha schedule (official) | Vote scheduled Thu 3 Dec; debate 2 Dec; Lok Sabha 363–166 on 1 Dec (labelled) |
| 2 | Mauritania boat, 100+ feared dead | NDTV + BBC | 3 Dec 01:10 |
| 3 | Kyiv embassy hit, 24 killed | BBC | 3 Dec 02:39 |
| 4 | Kim heads home | S. Korea NIS via Reuters | Expected return Thu 3 Dec; train left Beijing 2 Dec (labelled) |
| 5 | UK arrests two over Iran | BBC | 3 Dec 05:06 |
| 6 | AAP MLAs quit for BJP | The Hindu | 3 Dec 01:38 |
| 7 | Gukesh draws Game 7 | India Today | 3 Dec 00:09 (game played Wed 2 Dec) |
| 8 | NASA space greens | Times of India | 3 Dec 00:53 |
| 9 | US Supreme Court weighs gun bans | Reported | 3 Dec |
| 10 | UK bans smart glasses | Reported | 3 Dec |
| 11 | Women's Trophy fixtures | The Hindu | 3 Dec 03:03 |
| 12 | Brent above $96 | Jagran Josh | 3 Dec (tanker strike 2 Dec, labelled) |
| 13 | Sensex −852 to 83,630 | Jagran Josh | 3 Dec |

### The 27 grid stories — source + first-reported time

| # | Story | Source | First reported |
|---|-------|--------|----------------|
| 14 | Kharge: coercion on bills; Shah hits back | Times of India | 3 Dec 00:31 |
| 15 | JD(U) MLA Anant Singh backs the Bills | The Hindu | 3 Dec 02:37 |
| 16 | Modi appeals for unanimous RS vote | News18 live | 3 Dec |
| 17 | Rajya Sabha adjourned till 11am; vote today | Live desk | 3 Dec |
| 18 | Nigeria Senate passes N66.46trn budget | Nigerian papers | 3 Dec |
| 19 | Senate orders CBN audit of bank charges | Nigerian papers | 3 Dec |
| 20 | Dangote shares −10% after record IPO debut | Nigerian papers | 3 Dec |
| 21 | Greece to move migrants to Rwanda in April | Nigerian papers | 3 Dec |
| 22 | S. Africa probes funeral scam; 122 bodies | Nigerian papers | 3 Dec |
| 23 | S. Africa names Nigerians in car fraud probe | Nigerian papers | 3 Dec |
| 24 | 58% of GBV survivors silent as EU acts | Nigerian papers | 3 Dec |
| 25 | Saudi Arabia: 13 rain warnings for 3 Dec | Forecast | 3 Dec |
| 26 | US opposes renaming John Wayne Airport | Nigerian papers | 3 Dec |
| 27 | UK nursery pays £221,500 to abused children | Nigerian papers | 3 Dec |
| 28 | Ogun nurses begin seven-day strike | Nigerian papers | 3 Dec |
| 29 | Atiku pledges to release Osun LG funds | Nigerian papers | 3 Dec |
| 30 | NBA demands probe into Oyo chairman death | Nigerian papers | 3 Dec |
| 31 | Court bars EFCC from arresting Archbishop | Nigerian papers | 3 Dec |
| 32 | Google Pixel 11 is now cheaper | India Today | 3 Dec 02:40 |
| 33 | Gunmaaster G9 box office, Day 6 | Sacnilk | 3 Dec 00:26 |
| 34 | SMAT: Abhishek run-fest; Punjab down Mumbai | Reported | 3 Dec |
| 35 | Jitesh stars for Baroda in SMAT run-fest | Reported | 3 Dec |
| 36 | Barcelona vs Atlético Madrid tonight | Reported | 3 Dec |
| 37 | BJP MLA's son accused of wedding shooting | Times of India | 3 Dec 00:01 |
| 38 | Paraguay ex-first lady charged over Ueno | Reported | 3 Dec |
| 39 | Tata–Air India ₹11,500cr after ₹22,238cr loss | Jagran Josh | 3 Dec |
| 40 | Epstein bill reaches Trump (Senate 2 Dec) | Reported | Senate passed 2 Dec (labelled); reaches Trump 3 Dec |

### Excluded on purpose (DATE CHECK box) — true dates

Warren Buffett died 1 Dec; Michael Caine died 1 Dec; Alaska 7.5 quake
29 Nov; Mexico 6.8 quake 30 Nov; MSF Gaza attack 27 Nov; Lok Sabha
passed the Bill 1 Dec; Kim arrived in Beijing 1 Dec; Oxford
'Slopaganda' Word of the Year 1 Dec; IND–NZ Test drawn 1 Dec; Hormuz
LNG tanker struck 2 Dec. These were the week's biggest stories in
aggregators' "3 December" lists, but none of them happened or was first
reported on 3 December, so none of them is presented as 3 December news.

## Grader test

Two runs of `draw.py` are byte-identical; `main.py` run twice in a bare
environment writes the same bytes. Image: 1024×1024, under 1 MiB.
