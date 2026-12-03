#!/usr/bin/env python3
"""Build design/composition.html — 1024x1024 draft the builder screenshots.
Offline: system fonts only (Georgia/Arial), local JPG/SVG assets.
Data mirrors stories.md / NEWS-SOURCES.md; numbers per design.md section 0.
"""
import os

BASE = os.path.expanduser("~/workspace/news-image-20261203-v2/design")
# (n, kicker, headline, summary, source, status, img_or_thumb, chip, why)
HEROES = [
    (1, "KYIV — UKRAINE", "KYIV HIT AS WAR WIDENS",
     "Overnight Russian drone and missile strikes kill 25 across Ukraine; the German embassy and National Opera are damaged.",
     "Reuters · BBC", "CONFIRMED", "hero-kyiv.jpg", "25 KILLED",
     "NATO warns the war could \u2018metastasise\u2019 beyond Ukraine."),
    (13, "BEIJING — CHINA", "KIM WRAPS UP CHINA VISIT",
     "Kim Jong Un ends his first state visit to Beijing in 44 years after two meetings with Xi Jinping.",
     "JoongAng Daily · AFP", "CONFIRMED", "hero-kim-train.jpg", "44 YEARS",
     "Beijing\u2013Pyongyang ties reset."),
    (48, "SUMATRA — INDONESIA", "SUMATRA FLOODS: 811 DEAD",
     "BNPB: floods and landslides kill 811 and leave 623 missing across Aceh, North and West Sumatra.",
     "Xinhua · BNPB", "OFFICIAL", "hero-sumatra.jpg", "811 DEAD",
     "The day\u2019s deadliest toll \u2014 and the count is still rising."),
]
SMALLS = [
    (2, "ODESA — UKRAINE", "RUSSIA HITS SHIPS OFF ODESA",
     "Two cargo vessels struck near Odesa; Moscow claims they carried arms for Ukraine.",
     "Reuters", "CONFIRMED", "small-odesa-ship.jpg", "2 SHIPS",
     "Black Sea shipping \u2014 Ukraine\u2019s grain lifeline \u2014 is now a target."),
    (4, "RIYADH — SAUDI ARABIA", "HOUTHI DEBRIS HITS RIYADH",
     "Saudi-led coalition downs a Houthi cruise missile; debris injures 4. A Lahij drone kills 4 children.",
     "Middle East Eye · Reuters", "CONFIRMED", "small-riyadh.jpg", "4 HURT",
     "The first Houthi strike to reach Riyadh\u2019s streets in this round."),
    (5, "HORMUZ — GULF", "TANKERS HIT BY MINES",
     "Iran says 5 tankers hit sea mines near Hormuz; an LNG carrier was attacked off Oman.",
     "Reuters", "CLAIM", "small-hormuz-tanker.jpg", "5 TANKERS*",
     "Gulf shipping fears push Brent up a third day."),
    (7, "GAZA — PALESTINE", "FLOODS HIT 20,000 TENTS",
     "Winter rain swamps Gaza camps and floods hospital wards with muddy water.",
     "Reuters", "CONFIRMED", "small-gaza-tents.jpg", "20,000+ TENTS",
     "Winter + war: 20,000+ families face the cold with no dry shelter."),
    (8, "BLUE NILE — SUDAN", "SUDAN FIGHTING DISPLACES 3,000",
     "Blue Nile battles displace ~3,000; child malnutrition is above 24%.",
     "Xinhua · OCHA", "CONFIRMED", "small-sudan.jpg", "3,000 FLEE",
     "A forgotten war\u2019s hunger crisis deepens."),
    (9, "MYANMAR", "MYANMAR HIT SCHOOLS, CLINICS",
     "Reuters finds 144 strikes on schools and hospitals since Jan; 143 killed.",
     "Reuters", "CONFIRMED", "small-myanmar-school.jpg", "144 STRIKES",
     "Schools and clinics are being hit systematically, Reuters finds."),
    (12, "PAPUA — INDONESIA", "PAPUA UNREST",
     "Riots spread from Kendari to Jayapura; at least 10 dead, other reports up to 17.",
     "Reuters · AP", "CONFIRMED", "small-papua.jpg", "AT LEAST 10 DEAD",
     "Jakarta sends its top security chiefs to Papua."),
    (37, "GENEVA — CLIMATE", "SUPER EL NINO TO LAST TO 2027",
     "WMO: the strongest El Ni\u00f1o since 1950 will persist into 2027.",
     "Reuters · WMO", "OFFICIAL", "small-elnino.jpg", "SINCE 1950",
     "The strongest El Ni\u00f1o since 1950 will shape weather into 2027."),
    (39, "WASHINGTON — US", "HUANG FACES SENATE TODAY",
     "Nvidia chief faces a public hearing on chip smuggling after 12 hours of closed testimony.",
     "BBC · CNBC", "CONFIRMED", "small-huang-hearing.jpg", "12 HRS",
     "The chip-smuggling probe reaches the top of Nvidia."),
    (40, "SPACE — NASA", "CLIPPER SET FOR FLYBY",
     "Europa Clipper\u2019s Earth gravity assist due 15:14 EST (20:14 UTC), 3,140 km up.",
     "NASA", "OFFICIAL", "small-clipper.jpg", "20:14 UTC",
     "A slingshot past Earth sends Clipper on to Jupiter."),
]
# ALSO rows: (n, headline, source)
ALSO = [
    (3, "BERLIN SUMMONS RUSSIAN ENVOY over Kyiv drone incident", "Reuters"),
    (6, "RUSSIA LAUNCHES STARLINK RIVAL \u2014 Rassvet batch in orbit", "Reuters"),
    (10, "BEIRUT CLASHES DAY 2 \u2014 Hezbollah supporters vs troops", "IANS"),
    (11, "DRONE HITS UN HOUSE in Nyala, Darfur", "OCHA"),
    (14, "EISENKOT PATH NARROWS \u2014 Bennett balks; deadline Sunday", "Reuters"),
    (15, "DENMARK SIGNS NUCLEAR PACT WITH FRANCE", "Reuters"),
    (16, "OSCE MEETS IN LUGANO \u2014 future of forum clouded", "Reuters"),
    (17, "SERBIA\u2019S NIS SEEKS US SANCTIONS WAIVER", "Reuters"),
    (18, "MERCOSUR SUMMIT OPENS \u2014 Lula presses unity", "Folha"),
    (19, "INDIA DELIMITATION VOTE DUE \u2014 Rajya Sabha debates overnight", "Particle News"),
    (20, "TRUMP WEIGHS HEGSETH SUCCESSORS", "Wash. Post"),
    (21, "FORT HOOD EXECUTION CLEARED \u2014 firing squad Sat 5 Dec", "France 24"),
    (22, "SUPREME COURT WEIGHS AR-15 BANS", "BBC"),
    (23, "RESSA FACES ICC JUDGES TODAY \u2014 10:00 The Hague", "Abogado"),
    (24, "EU INTEL CELL STARTS work in Brussels", "Euractiv"),
    (25, "INDIA-US TRADE TALKS in New Delhi", "Reuters"),
    (26, "SINGAPORE PM IN VIETNAM \u2014 Wong in Ho Chi Minh City", "CNA"),
    (27, "DANANTARA CUTS BUMN \u2014 1,000 state firms to 70 by 2027", "Reuters"),
    (28, "JAPAN-CHINA PATROLS \u2014 Tokyo stays alert after air patrols", "Reuters"),
    (29, "DOLLAR HITS 21-MO HIGH \u2014 DXY 105.09; yen at 160", "Reuters"),
    (30, "BITCOIN UNDER $60,000 \u2014 ETF outflows hit 10 days", "KuCoin"),
    (31, "OIL UP THIRD DAY \u2014 Brent ~$95.40", "Reuters"),
    (32, "GOLD NEAR $3,692 an ounce", "KuCoin"),
    (33, "RBI DECISION FRIDAY \u2014 expectations reported today", "Reuters"),
    (34, "ARGENTINA POVERTY 43.4% in Q3 2026", "Buenos Aires Times"),
    (35, "WORLD BANK CUTS PHILIPPINES GROWTH to 2.5%", "Phil. Star"),
    (36, "SALESFORCE & MACY\u2019S SLIDE \u2014 ADP: 76,000 jobs", "CNBC"),
    (38, "KAIST ALZHEIMER STUDY links copper to disease", "KAIST"),
    (41, "VODAFONE\u2019S \u20ac433M AFRICA BET \u2014 65m customers, 5 nations", "Addis Standard"),
    (42, "UNESCO LISTS N. KOREA TAEKWONDO \u2014 solo listing", "Yonhap"),
    (43, "SPOTIFY WRAPPED 2026 IS OUT \u2014 Audio Twin debuts", "TechTimes"),
    (44, "LA SCALA DROPS BLACKFACE in Otello", "The Guardian"),
    (45, "KAMILLE FOR EUROVISION 2027 \u2014 to represent the UK", "BBC"),
    (46, "IBRAHIM MAHAMA TOPS ART POWER LIST again", "The Guardian"),
    (47, "GUKESH-SINDAROV G8 \u2014 due 14:00 GMT", "ChessWorld"),
    (49, "RECORD STORM FLOODS SOUTHERN CALIFORNIA \u2014 1 presumed dead", "BBC"),
    (50, "MACKAY QUAKE 5.3 \u2014 1,000+ felt reports, no tsunami", "Geoscience AU"),
    (51, "INDIA BANK STRIKE \u2014 ~250,000 staff strike over IDBI sale", "The Hindu"),
    (52, "ASSAD AIDE TO FRANCE \u2014 Bassam Hassan extradited", "Reuters"),
    (53, "VC FOR DAVID HORE \u2014 Victoria Cross announced", "Gov-Gen AU"),
    (54, "ASIO WARNS OF ATTACKS \u2014 copycat antisemitic risk", "SMH"),
    (55, "JAPAN-US YEN TALKS \u2014 Katayama-Bessent due ~14:00 GMT", "Reuters"),
]
assert len(ALSO) == 42, len(ALSO)
assert len({n for n, *_ in HEROES + SMALLS + ALSO}) == 55

PILL = {"OFFICIAL": "#1E7D32", "CONFIRMED": "#1565C0", "REPORTED": "#E65100", "CLAIM": "#B71C1C"}

def card(n, kick, head, summ, src, status, img, chip, why, cls):
    why_html = f'<p class="why">WHY IT MATTERS: {why}</p>' if cls == "hero" else ''
    return (f'<div class="card {cls}"><div class="imgwrap"><img src="scenes/{img}">'
            f'<span class="badge">{n}</span><span class="chip">{chip}</span></div>'
            f'<div class="kicker">{kick}</div><h2>{head}</h2><p>{summ}</p>'
            f'{why_html}'
            f'<div class="meta"><span class="src">{src}</span>'
            f'<span class="pill" style="background:{PILL[status]}">{status}</span></div></div>')

heroes_html = "".join(card(*h, "hero") for h in HEROES)
smalls_html = "".join(card(*s, "small") for s in SMALLS)

cols = [ALSO[i * 14:(i + 1) * 14] for i in range(3)]
also_html = ""
for col in cols:
    rows = "".join(
        f'<div class="arow"><img class="ath" src="thumbs/t{n:02d}.svg">'
        f'<span class="anum">{n}</span><span class="ahead">{h} '
        f'<em>({s})</em></span></div>' for n, h, s in col)
    also_html += f'<div class="acol">{rows}</div>'

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<title>The World in One Day — Thursday 3 December 2026</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#888;font-family:Arial,Helvetica,sans-serif}}
.page{{width:1024px;height:1024px;background:#F5EFE0;color:#1A1A1A;margin:0 auto;overflow:hidden}}
.mast{{background:#12263F;color:#F5EFE0;height:52px;display:flex;align-items:center;padding:0 14px}}
.mast .t1{{font-size:26px;font-weight:bold;letter-spacing:2px;flex:1}}
.mast .t2{{font-size:10px;letter-spacing:1px;text-align:right;line-height:1.3}}
.datebox{{background:#D9A441;color:#12263F;font-weight:bold;text-align:center;padding:4px 10px;margin-left:12px;line-height:1.1}}
.datebox b{{font-size:17px}}.datebox span{{font-size:10px;letter-spacing:1px}}
.dateline{{padding:5px 14px 0}}h1{{font-family:Georgia,'Times New Roman',serif;font-size:40px;color:#12263F;line-height:1}}
.subhead{{color:#C8102E;font-weight:bold;font-size:13px;margin-top:3px;letter-spacing:.3px}}
.nums{{display:flex;margin:8px 12px 0;border-top:3px solid #12263F;border-bottom:3px solid #12263F}}
.nums div{{flex:1;text-align:center;padding:3px 2px}}
.nums b{{font-size:22px;color:#C8102E;display:block}}
.nums span{{font-size:7.5px;letter-spacing:.5px;color:#12263F}}
.heroes{{display:flex;gap:8px;padding:5px 12px 0}}
.card{{background:#fff;border:1px solid #999;position:relative}}
.card.hero{{flex:1}}
.card.small{{width:195px}}
.imgwrap{{position:relative;overflow:hidden}}
.hero .imgwrap{{height:68px}}.small .imgwrap{{height:38px}}
.imgwrap img{{width:100%;height:100%;object-fit:cover;display:block}}
.badge{{position:absolute;top:4px;left:4px;background:#C8102E;color:#fff;font-weight:bold;font-size:11px;width:18px;height:18px;line-height:18px;text-align:center;border-radius:50%}}
.chip{{position:absolute;top:4px;right:4px;background:#C8102E;color:#fff;font-weight:bold;font-size:10px;padding:2px 5px}}
.kicker{{color:#C8102E;font-size:8.5px;font-weight:bold;letter-spacing:.5px;padding:3px 6px 0}}
.card h2{{font-size:13px;line-height:1.15;padding:2px 6px}}
.hero h2{{font-size:14px}}
.card p{{font-size:9.5px;line-height:1.25;padding:0 6px}}
.why{{font-size:9px;font-style:italic;color:#14594C;padding-top:2px}}
.meta{{display:flex;justify-content:space-between;align-items:center;padding:2px 6px 4px}}
.src{{font-size:8px;color:#5B6770}}.pill{{color:#fff;font-size:7.5px;font-weight:bold;padding:2px 5px;letter-spacing:.5px}}
.grid{{display:flex;flex-wrap:wrap;gap:5px;padding:4px 12px 0}}
.alsohead{{margin:3px 12px 0;background:#12263F;color:#F5EFE0;font-size:11px;font-weight:bold;letter-spacing:1px;padding:3px 8px}}
.alsowrap{{display:flex;gap:10px;padding:4px 12px 0}}
.acol{{flex:1;min-width:0}}
.arow{{display:flex;align-items:center;height:13px;border-bottom:1px solid #D8CFB8;gap:4px}}
.ath{{width:24px;height:13px;flex:none}}
.anum{{color:#C8102E;font-weight:bold;font-size:9px;flex:none}}
.ahead{{font-size:8.5px;line-height:1.1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}}
.ahead em{{color:#5B6770;font-style:normal}}
.tl{{display:flex;margin:4px 12px 0;border-top:2px solid #C8102E;border-bottom:2px solid #C8102E;padding:2px 0}}
.tl div{{flex:1;text-align:center;font-size:8.5px}}
.tl b{{color:#C8102E}}
.bottom{{display:flex;gap:10px;padding:4px 12px 0}}
.mapbox{{width:350px;flex:none}}
.mapbox img{{width:350px;height:96px;object-fit:cover;display:block;border:1px solid #999}}
.mapkey{{font-size:7.5px;line-height:1.4;color:#12263F}}
.dc{{flex:1;border:1px solid #C8102E;padding:5px 8px}}
.dc h3{{color:#C8102E;font-size:10px;letter-spacing:.5px}}
.dc p{{font-size:8.5px;line-height:1.45}}
.foot{{margin:3px 12px 0;border-top:2px solid #12263F;padding-top:2px;font-size:7.5px;line-height:1.4;color:#12263F}}
</style></head><body><div class="page">
<div class="mast"><div class="t1">THE WORLD IN ONE DAY</div>
<div class="t2">55 STORIES &middot; 11 REGIONS<br>ALL DATED 3 DEC 2026</div>
<div class="datebox"><b>3 DEC</b><br><span>2026</span></div></div>
<div class="dateline"><h1>Thursday 3 December 2026</h1>
<div class="subhead">KYIV: 25 KILLED AS WAR WIDENS &nbsp;&middot;&nbsp; KIM ENDS FIRST STATE VISIT IN 44 YEARS &nbsp;&middot;&nbsp; SUMATRA FLOODS KILL 811</div></div>
<div class="nums">
<div><b>25</b><span>KILLED IN UKRAINE</span></div>
<div><b>811</b><span>DEAD, SUMATRA FLOODS</span></div>
<div><b>20,000+</b><span>TENTS FLOODED, GAZA</span></div>
<div><b>144</b><span>STRIKES ON MYANMAR SCHOOLS</span></div>
<div><b>&yen;160</b><span>YEN VS DOLLAR</span></div>
<div><b>$95.40</b><span>BRENT CRUDE</span></div></div>
<div class="heroes">{heroes_html}</div>
<div class="grid">{smalls_html}</div>
<div class="alsohead">ALSO ON THURSDAY 3 DECEMBER &mdash; THE OTHER 42 STORIES</div>
<div class="alsowrap">{also_html}</div>
<div class="tl">
<div><b>01:27 UTC</b> Gaza floods reported</div>
<div><b>02:21 UTC</b> Mackay quake M5.3</div>
<div><b>03:18 UTC</b> Papua toll: at least 10</div>
<div><b>05:34 UTC</b> Kyiv strikes; Odesa ships hit</div>
<div><b>07:33 UTC</b> Kim in Tianjin, visit ends</div>
<div><b>20:14 UTC</b> Clipper Earth flyby *</div></div>
<div class="bottom"><div class="mapbox"><img src="svg/world-map.svg">
<div class="mapkey">WHERE IT HAPPENED &mdash; 1 KYIV &middot; 2 ODESA &middot; 4 RIYADH &middot; 5 HORMUZ &middot; 7 GAZA &middot; 8 BLUE NILE &middot; 9 MYANMAR<br>
12 JAYAPURA &middot; 13 BEIJING &middot; 37 EL NI&Ntilde;O &middot; 39 WASHINGTON &middot; 40 CLIPPER &middot; 48 SUMATRA</div></div>
<div class="dc"><h3>DATE CHECK &mdash; NOT 3 DECEMBER, LEFT OUT</h3>
<p>Mauritania boat: capsized 1 Dec; IOM statement 2 Dec &middot; November +2.05&deg;C: Copernicus published 2 Dec &middot; Warren Buffett died 1 Dec; Michael Caine died 2 Dec &middot; Kim reached Beijing 1 Dec; Estonia shut its Russia border 1 Dec &middot; Bougainville vote, Gaia DR4, MLB lockout &mdash; all 2 Dec &middot; Haaland&rsquo;s 100th goal, Boca Copa win, CAF Awards &mdash; played 2 Dec.<br>* Clipper flyby, chess G8, Ressa session and yen talks were scheduled after our 16:30 WIB cut-off.</p></div></div>
<div class="foot">HOW SURE: <b>OFFICIAL</b> = an authority&rsquo;s word &middot; <b>CONFIRMED</b> = 2+ outlets &middot; <b>REPORTED</b> = one outlet &middot; <b>CLAIM</b> = one side, unverified &middot; <b>SCHEDULED</b> = due after our 16:30 WIB cut-off. Scenes are drawn illustrations, not photographs. Every story happened or was first reported on Thu 3 Dec 2026.</div>
</div></body></html>
"""
out = os.path.join(BASE, "composition.html")
with open(out, "w") as f:
    f.write(html)
print("wrote", out, len(html), "bytes")
# sanity checks
import re
nums = sorted(int(x) for x in set(re.findall(r'class="badge">(\d+)<', html)) | set(re.findall(r'class="anum">(\d+)<', html)))
print("story numbers present:", len(nums), "min", min(nums), "max", max(nums), "missing:", [n for n in range(1, 56) if n not in nums])
for bad in ["224", "2,05", "161,47", "$95,53", "95.53"]:
    print(bad, "present?" , bad in html)
for good in ["25 KILLED", "811 DEAD", "20,000+", "$95.40", "20:14 UTC", "at least 10"]:
    print(good, "present?", good in html)
missing_files = [m for m in re.findall(r'(?:src)="([^"]+)"', html) if not os.path.exists(os.path.join(BASE, m))]
print("missing asset refs:", missing_files)
