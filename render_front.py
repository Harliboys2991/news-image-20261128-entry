"""Draw 'The World Today - Saturday, 28 November 2026' as a 1024x1024
newspaper front page. Every story below was verified from live reports
of 28 November 2026 before drawing. Deterministic: no clock, no random.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (90, 88, 82)
LIGHT = (228, 222, 210)
DARK = (24, 24, 28)
SKY = (178, 205, 224)
SUN = (232, 176, 66)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading):
    return para(draw, x, y, text, fnt, max_w, leading)


def rule(draw, x0, y, x1, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(draw, x, y, text):
    f = font(SANS_B, 20)
    draw.text((x, y), text, font=f, fill=RED)
    return y + 28


def draw_scene(draw, x, y, w, h):
    # Simple flat illustration: sky, sun, school building, smoke plume.
    draw.rectangle([x, y, x + w, y + h], fill=SKY, outline=INK, width=2)
    draw.ellipse([x + w - 78, y + 18, x + w - 18, y + 78], fill=SUN, outline=INK, width=2)
    # smoke plume: three grey circles rising from the roof
    for cx, cy, r in [(x + 90, y + 62, 26), (x + 118, y + 38, 32), (x + 152, y + 18, 24)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 148, 142), outline=(110, 108, 102), width=2)
    # school building
    bx, by, bw, bh = x + 30, y + 150, w - 60, h - 205
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(214, 196, 164), outline=INK, width=2)
    draw.polygon([(bx - 12, by), (bx + bw // 2, by - 42), (bx + bw + 12, by)], fill=(150, 52, 44), outline=INK)
    draw.rectangle([bx + bw // 2 - 22, by + bh - 62, bx + bw // 2 + 22, by + bh], fill=(96, 62, 40), outline=INK, width=2)
    for i in range(3):
        wx = bx + 24 + i * ((bw - 48) // 3)
        draw.rectangle([wx, by + 26, wx + 34, by + 62], fill=(240, 238, 228), outline=INK, width=2)
    draw.text((x + 14, y + h - 30), "ASADABAD, KUNAR", font=font(SANS_B, 16), fill=INK)
    # (label sits on a clear strip below the building: building is short
    # enough that its base ends above the label line)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36
    # Masthead
    f_mast = font(SERIF_B, 62)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 22), title, font=f_mast, fill=INK)
    rule(d, m, 100, W - m, 3)
    f_date = font(SANS_B, 22)
    d.text((m, 112), "SATURDAY, 28 NOVEMBER 2026", font=f_date, fill=INK)
    right = "ONE DAY  •  ONE IMAGE"
    d.text((W - m - d.textlength(right, font=f_date), 112), right, font=f_date, fill=GREY)
    rule(d, m, 144, W - m, 1)

    # Lead story
    y = 160
    y = kicker(d, m, y, "AFGHANISTAN  —  LEAD STORY")
    y = headline(d, m, y, "BLAST AT SCHOOL IN KUNAR KILLS 10, WOUNDS 110", font(SANS_B, 40), 560, 48)
    y = para(d, m, y + 6, "Most of the hurt are children. The blast at a primary and middle school outside Asadabad went off at 10 a.m. Officials say it began in a mining explosives depot beside the school; early findings point to negligence.", font(SANS, 20), 560, 27)
    draw_scene(d, 640, 160, 348, 300)
    rule(d, m, 478, W - m, 2)

    # Three columns
    col_w = 296
    xs = [m, m + 312, m + 624]
    y0 = 498
    heads = [
        ("MYANMAR", "AIRSTRIKES HIT WEDDING AND MARKET — AT LEAST 30 KILLED"),
        ("MIDDLE EAST", "SAUDI ARMY STOPS MISSILE AIMED AT RIYADH"),
        ("UKRAINE", "NINE DEAD AS RUSSIA FACES NEAR-RECORD DRONE WAVE"),
    ]
    bodies = [
        "A strike on a wedding in Moe Bye killed 21 people, among them five children, and wounded more than 40. A second strike hit a market in Mrauk-U, killing nine.",
        "Air defences stopped a cruise missile aimed at Riyadh. The Houthis claim hits on the airport and Jazan refinery; Riyadh has not confirmed them. An Israeli strike killed two Doctors Without Borders staff in Gaza.",
        "Russia said it downed 1,246 Ukrainian drones overnight. President Zelensky criticised President Trump's friendship with President Putin.",
    ]
    for x, (kick, head), body in zip(xs, heads, bodies):
        yy = kicker(d, x, y0, kick)
        yy = headline(d, x, yy, head, font(SANS_B, 22), col_w, 28)
        para(d, x, yy + 4, body, font(SANS, 17), col_w, 23)
    rule(d, m, 772, W - m, 2)

    # Also today
    y = 790
    y = kicker(d, m, y, "ALSO TODAY")
    y = para(d, m, y, "El Nino floods hit Peru and Ecuador; a helicopter crash killed eight in Peru. Taiwan voted in local elections under Chinese pressure. Netanyahu offered rival Eisenkot the first turn as prime minister. In Kenya, a court convicted cult leader Paul Mackenzie of the manslaughter of 123 followers.", font(SANS, 18), W - 2 * m, 25)

    # Markets ticker
    d.rectangle([m, 906, W - m, 950], fill=DARK)
    tick = "MARKETS, 28 NOV  •  S&P 500  7,297.49  +1.60%  •  NASDAQ  24,129.5  +2.31%  •  BRENT  $90.84  -3.98%  •  GOLD  $3,668.5  +3.75%"
    tsize = 17
    while d.textlength(tick, font=font(SANS_B, tsize)) > W - 2 * m - 24 and tsize > 10:
        tsize -= 1
    d.text((m + 12, 918), tick, font=font(SANS_B, tsize), fill=(247, 243, 234))
    d.text((m, 966), "The World Today  •  Saturday, 28 November 2026  •  Stories verified from reports of 28 November 2026", font=font(SANS, 15), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
