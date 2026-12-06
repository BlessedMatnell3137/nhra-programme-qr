"""Vector (SVG) version of the NHRA programme QR code, with the MoHCC logo embedded."""
import base64, io
import qrcode
from PIL import Image

URL = "https://claude.ai/artifact/TjUUoqzL3Tc7rZtNkKQWTj"
DGREEN, GREEN, GOLD = "#004024", "#00663a", "#ffc800"

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=4)
qr.add_data(URL); qr.make(fit=True)
m = qr.get_matrix()            # includes the 4-module quiet zone
N = len(m); n = qr.modules_count; o = 4

def in_finder(r, c):
    for fr, fc in [(0, 0), (0, n - 7), (n - 7, 0)]:
        if fr <= r - o < fr + 7 and fc <= c - o < fc + 7:
            return True
    return False

parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N} {N}" width="1200" height="1200" shape-rendering="geometricPrecision">',
         f'<rect width="{N}" height="{N}" fill="#fff"/>', f'<g fill="{DGREEN}">']
for r in range(N):
    for c in range(N):
        if m[r][c] and not in_finder(r, c):
            parts.append(f'<rect x="{c}" y="{r}" width="1" height="1" rx="0.42"/>')
parts.append('</g>')
for fr, fc in [(0, 0), (0, n - 7), (n - 7, 0)]:
    x, y = fc + o, fr + o
    parts.append(f'<rect x="{x}" y="{y}" width="7" height="7" rx="1.3" fill="{DGREEN}"/>'
                 f'<rect x="{x+1}" y="{y+1}" width="5" height="5" rx="0.9" fill="#fff"/>'
                 f'<rect x="{x+2}" y="{y+2}" width="3" height="3" rx="0.6" fill="{GREEN}"/>')

# centre badge with the logo
cx = N / 2; R = N * 0.15
logo = Image.open("assets/mohcc_logo.png").convert("RGBA").crop((200, 0, 1000, 800))
flat = Image.new("RGBA", logo.size, (255, 255, 255, 255)); flat.alpha_composite(logo)
buf = io.BytesIO(); flat.convert("RGB").resize((300, 300), Image.LANCZOS).save(buf, "JPEG", quality=82, optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()
ls = R * 2 * 0.80
parts.append(f'<circle cx="{cx}" cy="{cx}" r="{R + 0.4:.3f}" fill="#fff"/>'
             f'<circle cx="{cx}" cy="{cx}" r="{R - 0.17:.3f}" fill="#fff" stroke="{GOLD}" stroke-width="0.34"/>'
             f'<clipPath id="lc"><circle cx="{cx}" cy="{cx + R*0.03:.3f}" r="{ls/2:.3f}"/></clipPath>'
             f'<image href="data:image/jpeg;base64,{b64}" x="{cx - ls/2:.3f}" y="{cx - ls/2 + R*0.03:.3f}" width="{ls:.3f}" height="{ls:.3f}" clip-path="url(#lc)"/>')
parts.append('</svg>')
open("assets/NHRA_Programme_QR_code.svg", "w").write("".join(parts))
print("written", N)
