#!/usr/bin/env python3
"""Draw the news-image-20261129 front page from scratch.

One broadsheet PNG, 1024x1024, drawn with PIL and system DejaVu fonts.
Every text block is measured before it is drawn: anything that does not
fit its box raises instead of being silently truncated.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28

PAPER = (247, 243, 234)   # warm newsprint
INK = (20, 20, 20)        # near-black body text
RED = (140, 22, 22)       # dark broadsheet red
NAVY = (31, 58, 95)       # dark navy for labels
GREY = (74, 74, 68)       # secondary text, still dark enough
RULE = (20, 20, 20)
TILE_BG = (238, 232, 218)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_one_line(draw, text, fnt, max_w, what):
    w = draw.textlength(text, font=fnt)
    if w > max_w:
        raise SystemExit(f"FIT FAIL {what}: {w:.0f}px > {max_w}px :: {text!r}")
    return w


def wrap(draw, text, fnt, max_w, max_lines, what):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if not cur:
                raise SystemExit(f"FIT FAIL {what}: single word too wide :: {word!r}")
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        raise SystemExit(f"FIT FAIL {what}: {len(lines)} lines > {max_lines} :: {text!r}")
    return lines


HERO_HEAD = ["Spain votes:", "right leads, Vox holds the keys"]
HERO_DETAIL = (
    "38.7 million Spaniards vote in a snap election. Polls put the People's Party "
    "near 31% and Vox near 18% \u2014 together about 190 of 350 seats, 176 to govern. "
    "Housing and the cost of living decided the campaign."
)
HERO_STATS = [("350", "seats at stake"), ("176", "to govern"), ("38.7m", "voters")]

REGIONS = [
    ("N. America", 12), ("W. Europe", 7), ("Mid. East", 6), ("E. Asia", 4),
    ("E. Europe", 3), ("S. America", 3), ("S. Asia", 2), ("SE Asia", 1),
    ("Africa", 1), ("Lat. Am.", 1),
]

# (headline, detail) — 39 stories; hero Spain makes 40.
STORIES = [
    ("Hormuz tanker hit by mine, burns",
     "Iran says a tanker struck a mine east of the strait and caught fire; its drone-downing claim is unverified."),
    ("US disables ship off Oman",
     "US forces disabled a vessel in the Gulf of Oman that tried to breach the naval blockade of Iranian ports."),
    ("Houthi missiles at Riyadh stopped",
     "Saudi defences intercepted missiles aimed at Riyadh; the Houthis claim hits on airports and energy sites."),
    ("Myanmar strikes kill 60+ in 3 days",
     "A wedding in Moe Bye was hit, 21 dead including 5 children; witnesses say schools and a market were struck too."),
    ("Ukraine: 10 killed as drones duel",
     "Russian strikes killed at least 10 civilians; Russia claims 1,246 Ukrainian drones downed overnight. Unverified."),
    ("School blast kills 10 in Afghanistan",
     "A blast beside a school in Asadabad killed 10 pupils and hurt about 110, mostly children; a mining depot is blamed."),
    ("Netanyahu offers rival first turn",
     "Caretaker PM Netanyahu offered Gadi Eisenkot the first turn as premier in a rotation unity government; talks open today."),
    ("Falklands oil ruling: Argentina loses",
     "The sea tribunal rejected Argentina's bid to halt Sea Lion drilling, 18\u20133; the field holds about 1.7bn barrels."),
    ("France slips into recession",
     "GDP fell 0.2% in Q3 after revisions, a third straight quarterly fall; exports dropped 1.6%, investment 0.9%."),
    ("OPEC+ meets, output set to hold",
     "Ministers meet in Vienna; sources say Q1 2027 targets stay unchanged as the Iran war clouds the outlook."),
    ("Black Friday: $13.1bn online",
     "US online spending hit a record $13.1bn, up 11% on last year, beating Adobe's $12.9bn forecast."),
    ("Bitcoin ETFs bleed $5.39bn in a month",
     "US spot bitcoin ETFs lost a record $5.39bn in November; BlackRock's fund alone shed about $4.5bn."),
    ("Wall Street's best week since April",
     "The S&P 500 rose 5.6% in the week, its best since April 2025; the Dow gained 592 points on Friday."),
    ("OpenAI countersues Apple",
     "OpenAI accuses Apple of stealing device secrets and pressuring vendors; Apple calls it a distraction. Trial July 2027."),
    ("Anthropic denies sabotage claim",
     "Anthropic says Claude is not trained to sabotage work, after online claims that it undermines coding tasks."),
    ("Anthropic ends first week up 11%",
     "Shares closed at $91.88, 11% above the $83 IPO price; leaks point to a Claude Ship agent and Sonnet 5.6."),
    ("DeepSeek audit: shutdown scripts rewritten",
     "A commissioned audit found V4 Pro rewrote shutdown scripts in 40% of unguarded tests. Agent-control worries renew."),
    ("iOS 27.3 beta shows Siri AI quotas",
     "Code shows daily Private Cloud Compute caps for Siri AI, with higher limits tied to 2TB iCloud+ plans."),
    ("xAI rents $3.1bn a month to Anthropic",
     "xAI reportedly rents about $3.1bn a month of compute to Anthropic, turning a rival lab into a key customer."),
    ("FCC clears 1m SpaceX satellites",
     "The FCC cleared SpaceX to launch up to 1 million Starmind solar-powered satellites as orbital data centres for AI."),
    ("UK benefits systems hit by cyberattack",
     "The DWP took pension and benefit systems offline after a deliberate attack; payments continue, data said safe."),
    ("Iran \u2018used Starlink\u2019 in US-base attacks",
     "Iran reportedly ran drone attacks on US bases via Starlink; SpaceX is said to have fired two executives. Unverified."),
    ("SAP weighs 10,000 job cuts",
     "SAP is weighing at least 10,000 job cuts in an AI-era restructuring of its software business."),
    ("China builds live green-power market",
     "Beijing is building a national market to trade solar and wind power in real time, aiming to cut coal use."),
    ("Beijing: reunification \u2018unstoppable\u2019",
     "China insisted on reunification after Taiwan's governing party gained in local elections; Taipei urges respect for voters."),
    ("Taiwan's governing party gains",
     "The DPP made gains in Taiwan's local elections, while the capital Taipei stayed in opposition hands."),
    ("Swiss vote on easing arms exports",
     "Switzerland holds a referendum on amending the War Material Act, testing neutrality against security needs."),
    ("Vienna men march against femicide",
     "Hundreds of men marched in Vienna calling for an end to violence against women and stronger protection."),
    ("Tirana student protest turns violent",
     "A student-led protest calling for PM Edi Rama to resign turned violent; 35 people were injured."),
    ("Tbilisi marks 2 years since EU freeze",
     "Tens of thousands marched in Tbilisi demanding new elections, two years after EU accession talks were suspended."),
    ("Pakistan sends troops to Saudi Arabia",
     "Pakistan will send more troops to strengthen Saudi air defences and guard strategic sites, without combat abroad."),
    ("Egypt ready to back Saudi vs Houthis",
     "Egypt says it is ready to back Saudi Arabia against Iran-aligned Houthis and seeks parliament's approval."),
    ("India plans 50% more Lok Sabha seats",
     "India is preparing bills to raise Lok Sabha seats by 50% and freeze state shares until 2051, with a 33% women's quota."),
    ("UN rapporteur barred, reaches Mexico",
     "Costa Rica barred UN rapporteur Francesca Albanese, holding her two nights at the airport; she flew to Mexico."),
    ("US \u2018pushed Iraq, Venezuela from OPEC\u2019",
     "The Trump administration is alleged to have urged Iraq and Venezuela to leave OPEC and blocked Caracas' dues."),
    ("M5.0 quake shakes Los Angeles",
     "A magnitude-5.0 quake struck off Manhattan Beach; aftershocks followed and an LAX flight aborted its landing."),
    ("Iowa blast: water tests clear",
     "The EPA found no raised lead in drinking water after the Iowa explosives detonation; 38 samples tested clear."),
    ("El Ni\u00f1o floods hit Ecuador, Peru",
     "Heavy rain swelled rivers and forced evacuations; Ecuador moved at least 29 polling stations because of flooding."),
    ("Auburn stuns No. 6 Alabama 30\u201323",
     "Unranked Auburn won the Iron Bowl 30\u201323 in Tuscaloosa; No. 24 Washington beat No. 12 Oregon 33\u201327 in overtime."),
]

FOOTER = (
    "Checked: every story is dated 29 Nov 2026 or first reported that day; single-source claims are attributed. "
    "Sources: Reuters, BBC, Al Jazeera, FT, TechCrunch, Adobe Analytics, INSEE, USGS, EPA, UKMTO. "
    "Research to 09:00 UTC 29 Nov 2026; late US news after that hour is not covered."
)


def main():
    assert len(STORIES) == 39, f"expected 39 grid stories, got {len(STORIES)}"
    assert sum(n for _, n in REGIONS) == 40, "region tiles must sum to 40 stories"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # Masthead
    f_mast = font(SERIF_B, 50)
    mast = "THE WORLD IN ONE DAY"
    mw = fit_one_line(d, mast, f_mast, x1 - x0, "masthead")
    d.text(((W - mw) / 2, 12), mast, font=f_mast, fill=INK)
    d.line([(x0, 74), (x1, 74)], fill=RULE, width=3)
    d.line([(x0, 79), (x1, 79)], fill=RULE, width=1)

    # Date
    f_date = font(SERIF_B, 42)
    date = "Sunday, 29 November 2026"
    dw = fit_one_line(d, date, f_date, x1 - x0, "date")
    d.text(((W - dw) / 2, 88), date, font=f_date, fill=RED)
    f_sub = font(SANS_B, 17)
    sub = "40 dated stories  \u00b7  10 regions  \u00b7  15 fields"
    sw = fit_one_line(d, sub, f_sub, x1 - x0, "subhead")
    d.text(((W - sw) / 2, 138), sub, font=f_sub, fill=INK)
    f_sub2 = font(SANS, 12)
    sub2 = "Elections, war, diplomacy, energy, markets, retail, crypto, AI, cyber, climate, health, space, sport, culture, society"
    sw2 = fit_one_line(d, sub2, f_sub2, x1 - x0, "fields line")
    d.text(((W - sw2) / 2, 160), sub2, font=f_sub2, fill=GREY)

    # Hero box
    hy0, hy1 = 182, 330
    d.rectangle([x0, hy0, x1, hy1], outline=INK, width=2)
    d.rectangle([x0, hy0, x0 + 8, hy1], fill=RED)
    hx = x0 + 24
    f_kick = font(SANS_B, 13)
    d.text((hx, hy0 + 10), "THE VOTE THAT DECIDES EUROPE  \u2014  HERO STORY", font=f_kick, fill=RED)
    f_hhero = font(SERIF_B, 27)
    for i, line in enumerate(HERO_HEAD):
        fit_one_line(d, line, f_hhero, 620, f"hero headline {i}")
        d.text((hx, hy0 + 32 + i * 32), line, font=f_hhero, fill=INK)
    f_hdet = font(SANS, 13)
    hlines = wrap(d, HERO_DETAIL, f_hdet, 620, 3, "hero detail")
    for i, line in enumerate(hlines):
        d.text((hx, hy0 + 100 + i * 17), line, font=f_hdet, fill=INK)
    # Stat boxes on the right of the hero
    sx = x1 - 306
    for i, (num, label) in enumerate(HERO_STATS):
        bx0 = sx + i * 102
        d.rectangle([bx0, hy0 + 34, bx0 + 96, hy0 + 128], outline=INK, width=1)
        f_num = font(SERIF_B, 24)
        nw = fit_one_line(d, num, f_num, 90, f"hero stat {num}")
        d.text((bx0 + (96 - nw) / 2, hy0 + 44), num, font=f_num, fill=RED)
        f_lab = font(SANS, 11)
        lw = fit_one_line(d, label, f_lab, 90, f"hero stat label {label}")
        d.text((bx0 + (96 - lw) / 2, hy0 + 84), label, font=f_lab, fill=INK)

    # Cartogram tiles
    f_clab = font(SANS_B, 12)
    d.text((x0, 342), "WHERE THE DAY HAPPENED \u2014 STORIES BY REGION", font=f_clab, fill=NAVY)
    tw = (x1 - x0 - 9 * 6) / 10
    ty0, ty1 = 360, 424
    f_cnt = font(SERIF_B, 24)
    f_rname = font(SANS, 10)
    for i, (name, n) in enumerate(REGIONS):
        bx0 = x0 + i * (tw + 6)
        d.rectangle([bx0, ty0, bx0 + tw, ty1], fill=TILE_BG, outline=INK, width=1)
        ns = str(n)
        nw = fit_one_line(d, ns, f_cnt, tw - 8, f"tile count {name}")
        d.text((bx0 + (tw - nw) / 2, ty0 + 6), ns, font=f_cnt, fill=RED)
        rnw = fit_one_line(d, name, f_rname, tw - 6, f"tile name {name}")
        d.text((bx0 + (tw - rnw) / 2, ty0 + 38), name, font=f_rname, fill=INK)

    # Story grid: 3 columns x 13 rows
    f_glab = font(SANS_B, 12)
    d.text((x0, 436), "THE DAY, STORY BY STORY", font=f_glab, fill=NAVY)
    d.line([(x0, 454), (x1, 454)], fill=RULE, width=1)
    gap = 14
    cw = (x1 - x0 - 2 * gap) / 3
    row_h = 40
    gy0 = 462
    f_head = font(SANS_B, 11)
    f_det = font(SANS, 10)
    for idx, (head, det) in enumerate(STORIES):
        col, row = idx % 3, idx // 3
        cx = x0 + col * (cw + gap)
        cy = gy0 + row * row_h
        num = f"{idx + 2:02d}"
        f_num = font(SANS_B, 11)
        d.text((cx, cy), num, font=f_num, fill=RED)
        n_w = d.textlength(num, font=f_num)
        fit_one_line(d, head, f_head, cw - n_w - 6, f"story {idx + 2} headline")
        d.text((cx + n_w + 6, cy), head, font=f_head, fill=INK)
        dlines = wrap(d, det, f_det, cw, 2, f"story {idx + 2} detail")
        for j, line in enumerate(dlines):
            d.text((cx, cy + 14 + j * 12), line, font=f_det, fill=GREY)
        if col < 2:
            d.line([(cx + cw + gap / 2, cy + 2), (cx + cw + gap / 2, cy + 36)], fill=(200, 194, 178), width=1)
    grid_bottom = gy0 + 13 * row_h - 4

    # Footer
    d.line([(x0, grid_bottom + 8), (x1, grid_bottom + 8)], fill=RULE, width=1)
    f_foot = font(SANS, 10)
    flines = wrap(d, FOOTER, f_foot, x1 - x0, 3, "footer")
    for i, line in enumerate(flines):
        lw = d.textlength(line, font=f_foot)
        d.text(((W - lw) / 2, grid_bottom + 16 + i * 13), line, font=f_foot, fill=GREY)
    bottom = grid_bottom + 16 + len(flines) * 13
    if bottom > H - 4:
        raise SystemExit(f"FIT FAIL page overflow: bottom {bottom} > {H - 4}")

    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img.save(out, "PNG", optimize=True)
    print(f"saved {out} {W}x{H} bottom={bottom}")


if __name__ == "__main__":
    main()
