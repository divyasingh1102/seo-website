"""Generates every image used by the site (original artwork, WebP + AVIF).
Run once: python3 tools/make_images.py   (needs Pillow with WebP/AVIF support)"""
import math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img")
os.makedirs(OUT, exist_ok=True)
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf"
BOLD2 = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"
INK, GOLD = (10, 11, 16), (245, 182, 66)

def font(size):
    for p in (BOLD, BOLD2):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def save(img, name, q=82):
    rgb = img.convert("RGB")
    rgb.save(os.path.join(OUT, name + ".webp"), "WEBP", quality=q, method=6)
    rgb.save(os.path.join(OUT, name + ".avif"), "AVIF", quality=55)

def grad(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    px = ImageDraw.Draw(img)
    for y in range(h):
        t = y / (h - 1)
        px.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img

def beams(img, cx, cy, color, n=9, spread=1.1, seed=1):
    random.seed(seed)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = img.size
    for i in range(n):
        a = -spread / 2 + spread * i / (n - 1) + random.uniform(-.04, .04)
        L = max(w, h) * 1.6
        half = random.uniform(.015, .05)
        pts = [(cx, cy), (cx + L * math.sin(a - half), cy + L * math.cos(a - half)),
               (cx + L * math.sin(a + half), cy + L * math.cos(a + half))]
        d.polygon(pts, fill=color + (random.randint(14, 34),))
    layer = layer.filter(ImageFilter.GaussianBlur(10))
    img.paste(layer, (0, 0), layer)

def wrap(draw, text, f, maxw):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if draw.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = word
    lines.append(cur); return lines

# ---- posters (typographic artwork, 2:3) ----
POSTERS = [
    ("avengers-endgame", "Avengers: Endgame", "Action / Adventure", (120, 24, 40), (14, 10, 26), 4),
    ("interstellar", "Interstellar", "Sci-Fi / Drama", (18, 70, 96), (6, 10, 22), 7),
    ("inception", "Inception", "Sci-Fi / Thriller", (60, 62, 84), (8, 9, 16), 11),
    ("spider-man-no-way-home", "Spider-Man: No Way Home", "Action / Adventure", (150, 30, 50), (12, 16, 44), 15),
]
for slug, title, genre, c1, c2, seed in POSTERS:
    W, H = 480, 720
    img = grad(W, H, c1, c2)
    beams(img, W * .5, -40, GOLD, seed=seed)
    d = ImageDraw.Draw(img)
    d.rectangle([22, 22, W - 22, H - 22], outline=GOLD + (), width=2)
    f1, f2 = font(66), font(24)
    lines = wrap(d, title.upper(), f1, W - 90)
    y = H - 70 - len(lines) * 70 - 40
    for ln in lines:
        d.text((44, y), ln, font=f1, fill=(243, 242, 236)); y += 70
    d.text((44, H - 96), genre, font=f2, fill=GOLD)
    d.text((44, H - 62), "Book on CineBook", font=font(20), fill=(190, 190, 200))
    save(img, "poster-" + slug, 80)

# ---- hero (wide, dark, light beams over seat rows) ----
W, H = 1600, 900
img = grad(W, H, (18, 14, 30), (8, 8, 12))
beams(img, W * .72, -60, GOLD, n=11, spread=.9, seed=3)
d = ImageDraw.Draw(img)
for r in range(7):
    y = 520 + r * 54; scale = 1 + r * .22
    n = 18 - r
    sw = 56 * scale
    start = W / 2 - n * sw * 1.12 / 2
    for i in range(n):
        x = start + i * sw * 1.12
        shade = 22 + r * 5
        d.rounded_rectangle([x, y, x + sw, y + 36 * scale], radius=10, fill=(shade, shade - 4, shade + 12))
img = img.filter(ImageFilter.GaussianBlur(1.2))
save(img, "hero-cinema", 74)

# ---- Open Graph card ----
og = grad(1200, 630, (22, 16, 36), (9, 9, 14))
beams(og, 900, -40, GOLD, seed=5)
d = ImageDraw.Draw(og)
d.text((70, 200), "CineBook", font=font(150), fill=(243, 242, 236))
d.text((74, 370), "Movie tickets, booked in a minute.", font=font(46), fill=GOLD)
d.text((74, 440), "Live seat maps  |  Cinemas in Panipat, Delhi, Chandigarh, Gurugram", font=font(30), fill=(185, 187, 200))
og.convert("RGB").save(os.path.join(OUT, "og-image.jpg"), "JPEG", quality=84, optimize=True)

# ---- icons ----
def icon(size, name):
    im = Image.new("RGB", (size, size), INK)
    d = ImageDraw.Draw(im)
    m = size * .16
    d.rounded_rectangle([m, size * .3, size - m, size * .7], radius=size * .07, fill=GOLD)
    for k in (.42, .5, .58):
        d.ellipse([size * .66, size * k - size * .015, size * .69, size * k + size * .015], fill=INK)
    d.text((size * .5, size * .5), "CB", font=font(int(size * .28)), fill=INK, anchor="mm")
    im.save(os.path.join(OUT, name), "PNG", optimize=True)
icon(180, "apple-touch-icon.png"); icon(192, "icon-192.png"); icon(512, "icon-512.png")
open(os.path.join(OUT, "favicon.svg"), "w").write(
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0a0b10"/>'
 '<path d="M8 20h48v9a3 3 0 0 0 0 6v9H8v-9a3 3 0 0 0 0-6z" fill="#f5b642"/>'
 '<text x="32" y="38" font-family="Arial,sans-serif" font-weight="700" font-size="16" text-anchor="middle" fill="#0a0b10">CB</text></svg>')
print("images done")
