"""QR code (PNG) and print card (PNG + PDF) for the NHRA programme, with the MoHCC logo."""
import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import RoundedModuleDrawer
from qrcode.image.styles.colormasks import SolidFillColorMask
from PIL import Image, ImageDraw, ImageFont, ImageFilter

URL = "https://claude.ai/artifact/TjUUoqzL3Tc7rZtNkKQWTj"
GREEN = (0, 102, 58)
DGREEN = (0, 64, 36)
GOLD = (255, 200, 0)
RED = (210, 16, 52)
BLACK = (17, 17, 17)
WHITE = (255, 255, 255)
F = "/usr/share/fonts/truetype/google-fonts/"
def font(w, s): return ImageFont.truetype(F + f"Poppins-{w}.ttf", s)

# ---------- QR with rounded modules, high error correction for centre badge ----------
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=30, border=4)
qr.add_data(URL); qr.make(fit=True)
q = qr.make_image(image_factory=StyledPilImage,
                  module_drawer=RoundedModuleDrawer(radius_ratio=1),
                  color_mask=SolidFillColorMask(back_color=WHITE, front_color=DGREEN)).convert("RGB")

# Re-draw the three finder patterns as crisp rounded squares
n = qr.modules_count; b = 30; off = 4 * b
d = ImageDraw.Draw(q)
for (r, c) in [(0, 0), (0, n - 7), (n - 7, 0)]:
    x, y = off + c * b, off + r * b
    d.rectangle([x - 4, y - 4, x + 7 * b + 4, y + 7 * b + 4], fill=WHITE)
    d.rounded_rectangle([x, y, x + 7 * b - 1, y + 7 * b - 1], radius=0.55 * b, fill=DGREEN)
    d.rounded_rectangle([x + b, y + b, x + 6 * b - 1, y + 6 * b - 1], radius=0.35 * b, fill=WHITE)
    d.rounded_rectangle([x + 2 * b, y + 2 * b, x + 5 * b - 1, y + 5 * b - 1], radius=0.3 * b, fill=GREEN)

# Centre badge: MoHCC logo on a white disc with a gold ring
W, H = q.size
cx, cy = W // 2, H // 2
R = int(W * 0.15)
logo = Image.open("assets/mohcc_logo.png").convert("RGBA").crop((200, 0, 1000, 800))
flat = Image.new("RGBA", logo.size, (255, 255, 255, 255)); flat.alpha_composite(logo)
ls = int(R * 2 * 0.80)
flat = flat.convert("RGB").resize((ls, ls), Image.LANCZOS)
d.ellipse([cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12], fill=WHITE)
d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=WHITE, outline=GOLD, width=10)
mask = Image.new("L", (ls, ls), 0)
ImageDraw.Draw(mask).ellipse([0, 0, ls - 1, ls - 1], fill=255)
q.paste(flat, (cx - ls // 2, cy - ls // 2 + int(R * 0.03)), mask)
q.save("assets/NHRA_Programme_QR_code.png", dpi=(300, 300))

# ---------- Poster card 1800 x 2550 (6 x 8.5 in at 300 dpi) ----------
CW, CH = 1800, 2550
card = Image.new("RGB", (CW, CH), WHITE)
d = ImageDraw.Draw(card)

def flag(y, h):
    cols = [GREEN, GOLD, RED, BLACK, RED, GOLD, GREEN]
    w = CW / len(cols)
    for i, c in enumerate(cols):
        d.rectangle([round(i * w), y, round((i + 1) * w), y + h], fill=c)

def center(text, y, f, fill):
    w = d.textlength(text, font=f)
    d.text(((CW - w) / 2, y), text, font=f, fill=fill)

# header band
flag(0, 28)
d.rectangle([0, 28, CW, 790], fill=GREEN)
center("MINISTRY OF HEALTH AND CHILD CARE", 120, font("Medium", 46), WHITE)
center("ZIMBABWE", 182, font("Medium", 40), GOLD)
d.line([(CW / 2 - 90, 260), (CW / 2 + 90, 260)], fill=GOLD, width=5)
center("National Health Research", 310, font("Bold", 92), WHITE)
center("Prioritisation & Scoring", 420, font("Bold", 92), WHITE)
center("Meeting", 530, font("Bold", 92), WHITE)
center("7 – 11 December 2026  ·  Kadoma Ranch Hotel", 650, font("Regular", 44), (220, 240, 228))

# gold "scan" pill overlapping the header edge
pill = "SCAN FOR THE FULL PROGRAMME"
pf = font("Bold", 48)
pw = d.textlength(pill, font=pf) + 120
d.rounded_rectangle([(CW - pw) / 2, 745, (CW + pw) / 2, 835], radius=45, fill=GOLD)
center(pill, 760, pf, DGREEN)

# QR panel with soft shadow
qs = 1180
qi = q.resize((qs, qs), Image.NEAREST)
px, py = (CW - qs) // 2, 930
shadow = Image.new("L", (CW, CH), 0)
ImageDraw.Draw(shadow).rounded_rectangle([px - 50, py - 34, px + qs + 50, py + qs + 66], radius=60, fill=60)
shadow = shadow.filter(ImageFilter.GaussianBlur(30))
card.paste((200, 214, 205), mask=shadow)
d = ImageDraw.Draw(card)
d.rounded_rectangle([px - 50, py - 50, px + qs + 50, py + qs + 50], radius=60, fill=WHITE, outline=(222, 232, 225), width=4)
card.paste(qi, (px, py))

# instructions
y = py + qs + 110
center("Point your phone camera at the code", y, font("Medium", 50), BLACK)
center("Day-by-day sessions, times and facilitators", y + 72, font("Regular", 42), (90, 106, 97))

# footer
d.rectangle([0, CH - 190, CW, CH - 28], fill=DGREEN)
center("Shaping Zimbabwe's National Health Research Agenda", CH - 150, font("Medium", 42), WHITE)
center("Programme final draft · 06-12-26", CH - 90, font("Regular", 34), GOLD)
flag(CH - 28, 28)

card.save("assets/NHRA_Programme_QR_card.png", dpi=(300, 300))
card.save("assets/NHRA_Programme_QR_card.pdf", resolution=300)
print(q.size, n)
