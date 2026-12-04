#!/usr/bin/env python3
"""Draw the entry image for make.fun bounty news-image-20261204.

A newspaper front-page poster summing up the world news of Friday
4 December 2026 in one 1024x1024 PNG. Run: python3 make_image.py
Writes entry.png next to this file. Stories, as reported that day:

  * Strait of Hormuz: three tankers were hit by explosions and fires
    after striking naval mines since Thursday night, Iran's IRGC Navy
    said; Saudi air defences intercepted a Houthi cruise missile
    aimed at Riyadh. (Gulf News, AP via Just Security)
  * Sarov, Russia: a fire at the Federal Nuclear Center, Russia's main
    nuclear research centre, killed five staff; radiation levels
    normal, no threat to the public. (Reuters, The Hindu)
  * Seoul: an appeals court cut former president Yoon Suk Yeol's jail
    sentence to 23 years in the North Korea drone case. (Reuters/Yonhap)
  * Indonesia: riots linked to the Papua independence drive killed 64
    and displaced thousands. (The Hindu)
  * Markets: the OECD raised its 2026 global growth forecast to 3.2%.
    (Gulf News)
  * Ticker: Israel struck armed suspects in southern Syria (Reuters);
    a 500-strong international force is to deploy to Gaza within two
    months (Al Jazeera); Trump denied a report he plans to replace
    defence chief Hegseth; India's central bank raised rates to 6%;
    Prince Harry lost his UK state-funded security case.
"""

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
BG = (248, 244, 234)
INK = (20, 20, 20)
ACCENT = (178, 34, 34)
MUTED = (96, 96, 96)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def fit_to(draw, text, path, size, limit, floor=12):
    """Shrink the font until the text fits within `limit` pixels."""
    while size > floor and draw.textlength(text, font=load(path, size)) > limit:
        size -= 2
    return load(path, size)


def split_lines(draw, text, fnt, limit):
    out, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= limit:
            current = trial
        else:
            out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def para(draw, pos, text, fnt, color, limit, spacing=1.14):
    """Draw wrapped text; return the y coordinate below the last line."""
    x, y = pos
    for line in split_lines(draw, text, fnt, limit):
        draw.text((x, y), line, font=fnt, fill=color)
        y += int(fnt.size * spacing)
    return y


def burst(draw, cx, cy, rings):
    """Concentric explosion circles, outermost first."""
    for r, color in rings:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def smoke(draw, puffs, color=(112, 112, 116)):
    for sx, sy, sr in puffs:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=color)


# ------------------------------------------------------------------ scenes
def scene_strait(dr, box):
    """Three tankers on the strait, the nearest burning, mines below."""
    x0, y0, x1, y1 = box
    dr.rectangle(box, fill=(171, 206, 215))
    dr.ellipse([x1 - 56, y0 + 8, x1 - 24, y0 + 40], fill=(255, 198, 70))
    sea = y0 + 92
    dr.rectangle([x0, sea, x1, y1], fill=(36, 104, 130))
    for wx in range(x0 + 14, x1 - 26, 54):
        dr.line([wx, y1 - 10, wx + 18, y1 - 10], fill=(126, 184, 200), width=3)
    # two distant tankers, small and grey-blue
    for tx, ty, tw in [(x0 + 18, sea + 6, 74), (x0 + 208, sea + 2, 86)]:
        dr.rectangle([tx, ty, tx + tw, ty + 12], fill=(58, 74, 92))
        dr.rectangle([tx + tw - 18, ty - 12, tx + tw - 6, ty], fill=(70, 88, 106))
    # the near tanker, bow on fire
    hx, hy = x0 + 96, sea + 34
    dr.polygon([(hx, hy), (hx + 216, hy), (hx + 200, hy + 22), (hx + 14, hy + 22)],
               fill=(36, 40, 48))
    dr.rectangle([hx + 6, hy - 7, hx + 210, hy], fill=(152, 54, 46))
    dr.rectangle([hx + 156, hy - 32, hx + 186, hy - 7], fill=(234, 234, 228))
    for i, col in enumerate([(198, 86, 62), (72, 122, 162), (92, 152, 98)]):
        dr.rectangle([hx + 26 + i * 38, hy - 24, hx + 58 + i * 38, hy - 8], fill=col)
    burst(dr, hx + 198, hy - 12, [(16, (255, 122, 26)), (11, (255, 178, 62)),
                                   (6, (255, 226, 122))])
    smoke(dr, [(hx + 208, hy - 34, 12), (hx + 226, hy - 46, 16)])
    # sea mines
    for mx, my in [(x0 + 44, y1 - 26), (x0 + 308, y1 - 20)]:
        mr = 13
        dr.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(22, 24, 28))
        for dx, dy in [(-16, -4), (16, -4), (-12, -12), (12, -12),
                       (0, -17), (-16, 6), (16, 6), (0, 17)]:
            dr.line([mx, my, mx + dx, my + dy], fill=(22, 24, 28), width=4)
            dr.ellipse([mx + dx - 3, my + dy - 3, mx + dx + 3, my + dy + 3],
                       fill=(22, 24, 28))


def scene_sarov(dr, box):
    """Industrial research complex at dusk, one hall on fire."""
    x0, y0, x1, y1 = box
    dr.rectangle(box, fill=(64, 58, 84))
    dr.ellipse([x1 - 48, y0 + 10, x1 - 18, y0 + 40], fill=(255, 214, 120))
    base = y1 - 34
    dr.rectangle([x0, base, x1, y1], fill=(28, 26, 34))
    # hall with dome and chimneys
    dr.rectangle([x0 + 30, base - 62, x0 + 210, base], fill=(44, 42, 56))
    dr.pieslice([x0 + 92, base - 96, x0 + 148, base - 40], 180, 360,
                fill=(52, 50, 66))
    for cx in (x0 + 226, x0 + 258, x0 + 290):
        dr.rectangle([cx, base - 78, cx + 16, base], fill=(58, 56, 70))
        dr.rectangle([cx - 3, base - 84, cx + 19, base - 78], fill=(70, 68, 84))
    # windows lit
    for wx in range(x0 + 42, x0 + 200, 26):
        dr.rectangle([wx, base - 44, wx + 12, base - 30], fill=(255, 205, 92))
    # fire on the right-hand hall
    burst(dr, x0 + 316, base - 40, [(30, (255, 122, 26)), (20, (255, 168, 50)),
                                     (11, (255, 216, 98))])
    smoke(dr, [(x0 + 330, base - 78, 16), (x0 + 348, base - 96, 21)])
    # warning triangle
    tx, ty = x0 + 330, y0 + 12
    dr.polygon([(tx, ty + 26), (tx + 15, ty), (tx + 30, ty + 26)], fill=(255, 205, 60))
    dr.text((tx + 13, ty + 8), "!", font=load(BOLD, 18), fill=INK)


def scene_seoul(dr, box):
    """Courthouse portico in an 80px strip, with a red 23 badge."""
    x0, y0, x1, y1 = box
    dr.rectangle(box, fill=(196, 190, 172))
    cx = (x0 + x1) // 2
    # pediment and entablature
    dr.polygon([(x0 + 10, y0 + 22), (cx, y0 + 2), (x1 - 10, y0 + 22)],
               fill=(120, 90, 70))
    dr.rectangle([x0 + 10, y0 + 22, x1 - 10, y0 + 28], fill=(96, 70, 54))
    # columns and base
    for col_x in (x0 + 30, x0 + 92, x0 + 154, x0 + 216, x0 + 278):
        dr.rectangle([col_x, y0 + 28, col_x + 14, y0 + 64], fill=(238, 232, 216))
    dr.rectangle([x0 + 10, y0 + 64, x1 - 10, y0 + 72], fill=(96, 70, 54))
    # red badge with the sentence length, drawn over the last column
    bx, by, br = x1 - 46, y0 + 44, 26
    dr.ellipse([bx - br, by - br, bx + br, by + br], fill=ACCENT)
    f_b = load(BOLD, 28)
    tw = dr.textlength("23", font=f_b)
    dr.text((bx - tw / 2, by - 16), "23", font=f_b, fill=WHITE)


def scene_papua(dr, box):
    """Green island on a blue sea, smoke rising from the hills."""
    x0, y0, x1, y1 = box
    dr.rectangle(box, fill=(174, 204, 216))
    sea = y0 + 52
    dr.rectangle([x0, sea, x1, y1], fill=(44, 116, 140))
    for wx in range(x0 + 12, x1 - 24, 48):
        dr.line([wx, y1 - 10, wx + 18, y1 - 10], fill=(130, 186, 202), width=3)
    # island: two hills and a beach line
    dr.polygon([(x0 + 8, sea), (x0 + 130, y0 + 12), (x0 + 250, sea)], fill=(74, 138, 78))
    dr.polygon([(x0 + 180, sea), (x0 + 300, y0 + 22), (x1 - 6, sea)], fill=(58, 120, 66))
    dr.line([x0 + 8, sea, x1 - 6, sea], fill=(240, 228, 190), width=3)
    # houses along the shore
    for hx in (x0 + 52, x0 + 150, x0 + 244):
        dr.polygon([(hx, sea - 2), (hx + 18, sea - 18), (hx + 36, sea - 2)],
                   fill=(150, 58, 44))
        dr.rectangle([hx + 5, sea - 2, hx + 31, sea + 8], fill=(96, 70, 50))
    # smoke columns
    smoke(dr, [(x0 + 130, y0 + 12, 9), (x0 + 142, y0 + 6, 6),
               (x0 + 300, y0 + 20, 8), (x0 + 312, y0 + 12, 6)])


def scene_markets(dr, box):
    """Rising bars and a globe arc on a dark board."""
    x0, y0, x1, y1 = box
    dr.rectangle(box, fill=(24, 30, 42))
    # small globe, top right, kept inside the strip
    dr.ellipse([x1 - 66, y0 + 10, x1 - 18, y0 + 58], outline=(70, 120, 150), width=3)
    dr.arc([x1 - 66, y0 + 10, x1 - 18, y0 + 58], 200, 340, fill=(90, 150, 180), width=2)
    # bars, all inside the strip, starting right of the label
    base = y1 - 8
    heights = [14, 20, 18, 28, 34, 42]
    bw, gap = 24, 8
    bx = x0 + 170
    for i, hgt in enumerate(heights):
        col = (96, 190, 110) if i < 5 else (255, 205, 92)
        dr.rectangle([bx + i * (bw + gap), base - hgt,
                      bx + i * (bw + gap) + bw, base], fill=col)
    dr.line([x0 + 18, base, x1 - 18, base], fill=(140, 150, 170), width=3)
    dr.text((x0 + 20, y0 + 16), "+3.2%", font=load(BOLD, 30), fill=(150, 220, 130))


# ------------------------------------------------------------------ layout
def story_panel(dr, box, kicker, headline, caption, scene):
    x0, y0, x1, y1 = box
    strip = 80
    scene(dr, (x0, y0, x1, y0 + strip))
    dr.rectangle(box, outline=INK, width=3)
    tx = x0 + 14
    y = y0 + strip + 7
    dr.text((tx, y), kicker, font=load(BOLD, 19), fill=ACCENT)
    y += 25
    y = para(dr, (tx, y), headline, load(BOLD, 30), INK, x1 - tx - 12, 1.05)
    y += 3
    para(dr, (tx, y), caption, load(PLAIN, 20), (40, 40, 40), x1 - tx - 12, 1.12)


def main():
    img = Image.new("RGB", (SIZE, SIZE), BG)
    dr = ImageDraw.Draw(img)
    m = 34

    eyebrow = "G L O B A L   N E W S   S U M M A R Y"
    f_eb = load(BOLD, 21)
    dr.text(((SIZE - dr.textlength(eyebrow, font=f_eb)) / 2, 16), eyebrow,
            font=f_eb, fill=MUTED)
    title = "THE WORLD IN ONE DAY"
    f_t = fit_to(dr, title, SERIF, 84, SIZE - 2 * m)
    dr.text(((SIZE - dr.textlength(title, font=f_t)) / 2, 42), title,
            font=f_t, fill=INK)
    dr.rectangle([m, 136, SIZE - m, 142], fill=INK)
    dr.rectangle([m, 150, SIZE - m, 196], fill=INK)
    f_d = load(BOLD, 34)
    date = "FRIDAY  4 DECEMBER 2026"
    dr.text(((SIZE - dr.textlength(date, font=f_d)) / 2, 158), date,
            font=f_d, fill=WHITE)

    # lead story: Hormuz, scene left, text right
    ly0, ly1 = 210, 446
    dr.rectangle([m, ly0, SIZE - m, ly1], outline=INK, width=3)
    scene_strait(dr, (m, ly0, m + 372, ly1))
    tx = m + 396
    y = ly0 + 16
    dr.text((tx, y), "STRAIT OF HORMUZ  \u2022  MIDDLE EAST", font=load(BOLD, 22),
            fill=ACCENT)
    y += 34
    y = para(dr, (tx, y), "Three tankers hit by mines in Strait of Hormuz",
             load(BOLD, 38), INK, SIZE - m - tx - 14, 1.08)
    y += 6
    para(dr, (tx, y),
         "Three tankers struck naval mines and caught fire since Thursday "
         "night, Iran's Guards said.",
         load(PLAIN, 22), (40, 40, 40), SIZE - m - tx - 14, 1.16)

    # grid of four stories
    gx1 = (SIZE - m) // 2 - 8
    gx2 = (SIZE + m) // 2 + 8
    story_panel(dr, (m, 460, gx1, 692), "SAROV, RUSSIA  \u2022  NUCLEAR",
                "Fire at nuclear centre kills five",
                "A blaze at Russia's main nuclear centre; radiation normal, "
                "officials said.", scene_sarov)
    story_panel(dr, (gx2, 460, SIZE - m, 692), "SEOUL  \u2022  JUSTICE",
                "Yoon's jail term cut to 23 years",
                "Appeals court cuts the ex-president's term in the N. Korea "
                "drone case.", scene_seoul)
    story_panel(dr, (m, 706, gx1, 938), "INDONESIA  \u2022  UNREST",
                "64 killed in Papua-linked riots",
                "Unrest tied to the Papua independence drive kills 64, "
                "displaces thousands.", scene_papua)
    story_panel(dr, (gx2, 706, SIZE - m, 938), "MARKETS  \u2022  ECONOMY",
                "OECD lifts global growth to 3.2%",
                "The world economy is upgraded for 2026 as growth beats "
                "forecasts.", scene_markets)

    # ticker band
    ty0 = 950
    dr.rectangle([m, ty0, SIZE - m, 1010], fill=INK)
    line1 = "SYRIA: Israel strikes armed suspects in the south \u2022 GAZA: 500-strong force to deploy in two months"
    dr.text((m + 14, ty0 + 7), line1,
            font=fit_to(dr, line1, BOLD, 20, SIZE - 2 * m - 28), fill=(255, 205, 92))
    line2 = "ALSO: Saudi downs Houthi missile aimed at Riyadh \u2022 RBI raises rates to 6% \u2022 Harry loses UK security case"
    dr.text((m + 14, ty0 + 34), line2,
            font=fit_to(dr, line2, PLAIN, 19, SIZE - 2 * m - 28), fill=WHITE)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
