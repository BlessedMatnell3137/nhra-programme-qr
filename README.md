# NHRA Programme QR Code

QR code and mobile programme page for the **National Health Research Prioritisation and Scoring Meeting**, Kadoma Ranch Hotel, 7–11 December 2026. Ministry of Health and Child Care, Zimbabwe.

## Contents

| Path | What it is |
|---|---|
| `assets/NHRA_Programme_QR_card.png` / `.pdf` | Print-ready QR card, 6 × 8.5 in at 300 dpi |
| `assets/NHRA_Programme_QR_code.png` | QR code alone, with the MoHCC logo in the centre |
| `assets/mohcc_logo.png` | MoHCC logo used in the code |
| `site/index.html` | Mobile programme page the QR code opens (day tabs, "Now" marker) |
| `scripts/make_qr.py` | Regenerates the QR code PNG and the print card (PNG + PDF) |
| `scripts/make_qr_svg.py` | Makes a vector SVG of the QR code with the logo embedded |

The QR code opens: https://claude.ai/artifact/TjUUoqzL3Tc7rZtNkKQWTj

## Regenerate

```bash
pip install "qrcode[pil]"
python scripts/make_qr.py       # run from the repository root
python scripts/make_qr_svg.py   # optional vector version
```

Both scripts read the logo from `assets/mohcc_logo.png` and write into `assets/`. The card uses the Poppins font from `/usr/share/fonts/truetype/google-fonts/`; change `F` in `make_qr.py` if your fonts live elsewhere.

To point the code somewhere else (for example GitHub Pages hosting `site/index.html`), change `URL` at the top of both scripts and run them again. The code uses error-correction level H so the centre logo does not stop it scanning.
