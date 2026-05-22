"""
Generate a cover page image matching the UET Lahore SQL Assignment design,
then embed it into a Word document at full page size.
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os
import math
import urllib.request

# ---------- Page size (A4 at 200 DPI) ----------
DPI = 200
PAGE_W = int(8.27 * DPI)   # ~1654
PAGE_H = int(11.69 * DPI)  # ~2338

# ---------- Colors ----------
NAVY = (24, 47, 95)          # dark navy blue (#182F5F)
NAVY_DEEP = (15, 31, 70)
NAVY_LIGHT = (40, 70, 130)
WHITE = (255, 255, 255)
GOLD = (212, 175, 55)
LIGHT_BG = (235, 235, 235)

OUT_DIR = "/projects/sandbox/testing"
COVER_PNG = os.path.join(OUT_DIR, "cover_page.png")
LOGO_PATH = os.path.join(OUT_DIR, "uet_logo.png")
BUILDING_PATH = os.path.join(OUT_DIR, "uet_building.jpg")


def download_assets():
    """Download UET Lahore logo and building photo (public sources)."""
    logo_urls = [
        "https://upload.wikimedia.org/wikipedia/en/thumb/8/8a/University_of_Engineering_and_Technology%2C_Lahore_logo.png/200px-University_of_Engineering_and_Technology%2C_Lahore_logo.png",
        "https://upload.wikimedia.org/wikipedia/en/8/8a/University_of_Engineering_and_Technology%2C_Lahore_logo.png",
    ]
    building_urls = [
        "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/Main_Block_UET_Lahore.jpg/1280px-Main_Block_UET_Lahore.jpg",
        "https://upload.wikimedia.org/wikipedia/commons/3/3a/Main_Block_UET_Lahore.jpg",
    ]

    headers = {"User-Agent": "Mozilla/5.0"}

    if not os.path.exists(LOGO_PATH):
        for u in logo_urls:
            try:
                req = urllib.request.Request(u, headers=headers)
                with urllib.request.urlopen(req, timeout=15) as r, open(LOGO_PATH, "wb") as f:
                    f.write(r.read())
                print(f"Downloaded logo from {u}")
                break
            except Exception as e:
                print(f"Logo download failed from {u}: {e}")

    if not os.path.exists(BUILDING_PATH):
        for u in building_urls:
            try:
                req = urllib.request.Request(u, headers=headers)
                with urllib.request.urlopen(req, timeout=20) as r, open(BUILDING_PATH, "wb") as f:
                    f.write(r.read())
                print(f"Downloaded building from {u}")
                break
            except Exception as e:
                print(f"Building download failed from {u}: {e}")


def find_font(bold=False, italic=False):
    """Find a usable font on the system."""
    candidates_regular = [
        "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/liberation-sans/LiberationSans-Regular.ttf",
    ]
    candidates_bold = [
        "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/liberation-sans/LiberationSans-Bold.ttf",
    ]
    pool = candidates_bold if bold else candidates_regular
    for p in pool:
        if os.path.exists(p):
            return p
    # fallback search
    for root, _, files in os.walk("/usr/share/fonts"):
        for f in files:
            if f.lower().endswith(".ttf"):
                return os.path.join(root, f)
    return None


FONT_REG = find_font(bold=False)
FONT_BOLD = find_font(bold=True)


def get_font(size, bold=True):
    path = FONT_BOLD if bold else FONT_REG
    if path:
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_curved_banner_top(img):
    """Top decorative wave banner in navy with vertical-line pattern overlay."""
    draw = ImageDraw.Draw(img, "RGBA")

    # Light back arc
    bw = PAGE_W
    bh = int(PAGE_H * 0.18)

    # Layer 1 - lighter shape behind
    pts = []
    for x in range(0, bw + 1, 6):
        t = x / bw
        y = bh * (0.55 + 0.45 * math.sin(math.pi * t * 1.2))
        pts.append((x, y))
    pts += [(bw, 0), (0, 0)]
    draw.polygon(pts, fill=NAVY_LIGHT + (180,))

    # Layer 2 - main navy curve
    pts = []
    for x in range(0, bw + 1, 6):
        t = x / bw
        y = bh * (0.35 + 0.55 * math.cos(math.pi * t))
        pts.append((x, y))
    pts += [(bw, 0), (0, 0)]
    draw.polygon(pts, fill=NAVY + (255,))

    # Vertical lines pattern (architectural feel) clipped to navy region
    line_layer = Image.new("RGBA", (PAGE_W, bh), (0, 0, 0, 0))
    ldraw = ImageDraw.Draw(line_layer)
    for x in range(0, PAGE_W, 14):
        ldraw.line([(x, 0), (x, bh)], fill=(255, 255, 255, 35), width=2)
    for x in range(0, PAGE_W, 70):
        ldraw.line([(x, 0), (x, bh)], fill=(255, 255, 255, 60), width=2)

    # Mask to the navy curve
    mask = Image.new("L", (PAGE_W, bh), 0)
    mdraw = ImageDraw.Draw(mask)
    pts2 = []
    for x in range(0, bw + 1, 6):
        t = x / bw
        y = bh * (0.35 + 0.55 * math.cos(math.pi * t))
        pts2.append((x, y))
    pts2 += [(bw, 0), (0, 0)]
    mdraw.polygon(pts2, fill=255)
    img.paste(line_layer, (0, 0), mask)

    # Thin gold accent line along bottom of banner
    pts_line = []
    for x in range(0, bw + 1, 4):
        t = x / bw
        y = bh * (0.35 + 0.55 * math.cos(math.pi * t))
        pts_line.append((x, y))
    draw.line(pts_line, fill=GOLD + (255,), width=3)


def draw_curved_banner_bottom(img):
    """Bottom navy banner with student details + decorative side curves."""
    draw = ImageDraw.Draw(img, "RGBA")

    bh_total = int(PAGE_H * 0.32)
    top_y = PAGE_H - bh_total

    # Light wave behind (top edge)
    pts = []
    for x in range(0, PAGE_W + 1, 6):
        t = x / PAGE_W
        y = top_y + 60 * math.sin(math.pi * t * 1.3)
        pts.append((x, y))
    pts += [(PAGE_W, PAGE_H), (0, PAGE_H)]
    draw.polygon(pts, fill=NAVY_LIGHT + (160,))

    # Main navy band
    pts = []
    for x in range(0, PAGE_W + 1, 6):
        t = x / PAGE_W
        y = top_y + 40 + 30 * math.cos(math.pi * t * 0.9)
        pts.append((x, y))
    pts += [(PAGE_W, PAGE_H), (0, PAGE_H)]
    draw.polygon(pts, fill=NAVY + (255,))

    # Gold accent line on top edge of bottom band
    pts_line = []
    for x in range(0, PAGE_W + 1, 4):
        t = x / PAGE_W
        y = top_y + 40 + 30 * math.cos(math.pi * t * 0.9)
        pts_line.append((x, y))
    draw.line(pts_line, fill=GOLD + (255,), width=3)


def add_building_background(img):
    """Add a faded UET building image as the central background."""
    if not os.path.exists(BUILDING_PATH):
        return
    try:
        b = Image.open(BUILDING_PATH).convert("RGB")
    except Exception as e:
        print(f"Could not open building image: {e}")
        return

    # Fit to a centered region
    region_w = int(PAGE_W * 0.85)
    region_h = int(PAGE_H * 0.55)
    b.thumbnail((region_w * 2, region_h * 2))

    # Crop to fit aspect
    bw, bh = b.size
    target_ratio = region_w / region_h
    src_ratio = bw / bh
    if src_ratio > target_ratio:
        new_w = int(bh * target_ratio)
        left = (bw - new_w) // 2
        b = b.crop((left, 0, left + new_w, bh))
    else:
        new_h = int(bw / target_ratio)
        top = (bh - new_h) // 2
        b = b.crop((0, top, bw, top + new_h))
    b = b.resize((region_w, region_h), Image.LANCZOS)

    # Fade / lighten
    fade = Image.new("RGB", b.size, (255, 255, 255))
    b = Image.blend(b, fade, 0.55)
    b = b.filter(ImageFilter.GaussianBlur(radius=1.2))

    # Soft mask edges
    mask = Image.new("L", b.size, 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.rectangle([0, 0, b.size[0], b.size[1]], fill=110)  # overall opacity
    mask = mask.filter(ImageFilter.GaussianBlur(radius=40))

    pos = ((PAGE_W - region_w) // 2, int(PAGE_H * 0.30))
    img.paste(b, pos, mask)


def add_logo(img):
    """Place UET logo near top center."""
    if not os.path.exists(LOGO_PATH):
        return
    try:
        logo = Image.open(LOGO_PATH).convert("RGBA")
    except Exception:
        return

    target_w = int(PAGE_W * 0.13)
    ratio = target_w / logo.size[0]
    target_h = int(logo.size[1] * ratio)
    logo = logo.resize((target_w, target_h), Image.LANCZOS)

    x = (PAGE_W - target_w) // 2
    y = int(PAGE_H * 0.075)
    img.paste(logo, (x, y), logo)


def draw_text_centered(draw, text, y, font, fill, letter_spacing=0):
    """Draw text horizontally centered. Optionally with letter spacing."""
    if letter_spacing == 0:
        bbox = draw.textbbox((0, 0), text, font=font)
        w = bbox[2] - bbox[0]
        x = (PAGE_W - w) // 2
        draw.text((x, y), text, font=font, fill=fill)
        return bbox[3] - bbox[1]
    else:
        # measure with spacing
        total_w = 0
        widths = []
        for ch in text:
            bb = draw.textbbox((0, 0), ch, font=font)
            cw = bb[2] - bb[0]
            widths.append(cw)
            total_w += cw + letter_spacing
        total_w -= letter_spacing
        x = (PAGE_W - total_w) // 2
        max_h = 0
        for ch, cw in zip(text, widths):
            draw.text((x, y), ch, font=font, fill=fill)
            x += cw + letter_spacing
            bb = draw.textbbox((0, 0), ch, font=font)
            max_h = max(max_h, bb[3] - bb[1])
        return max_h


def add_text_content(img):
    draw = ImageDraw.Draw(img, "RGBA")

    # University name (after logo)
    f_uni = get_font(int(PAGE_W * 0.034), bold=True)
    y = int(PAGE_H * 0.215)
    draw_text_centered(draw, "UNIVERSITY OF ENGINEERING", y, f_uni, NAVY)
    y += int(PAGE_W * 0.045)
    draw_text_centered(draw, "AND TECHNOLOGY, LAHORE", y, f_uni, NAVY)

    # Small "ARCT LAB - BS GAMING & ANIMATION" pill
    f_lab = get_font(int(PAGE_W * 0.018), bold=True)
    lab_text = "ARCT LAB - BS GAMING & ANIMATION"
    bbox = draw.textbbox((0, 0), lab_text, font=f_lab)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    pad_x = int(PAGE_W * 0.025)
    pad_y = int(PAGE_W * 0.012)
    box_w = tw + pad_x * 2
    box_h = th + pad_y * 2
    bx = (PAGE_W - box_w) // 2
    by = int(PAGE_H * 0.305)
    # Border rectangle
    draw.rectangle([bx, by, bx + box_w, by + box_h], outline=NAVY, width=3)
    draw.text((bx + pad_x, by + pad_y - 4), lab_text, font=f_lab, fill=NAVY)

    # Big "SQL" + "ASSIGNMENT" title
    f_title = get_font(int(PAGE_W * 0.13), bold=True)
    f_title2 = get_font(int(PAGE_W * 0.105), bold=True)

    y_title = int(PAGE_H * 0.36)
    draw_text_centered(draw, "SQL", y_title, f_title, NAVY)
    y_title2 = y_title + int(PAGE_W * 0.13) + int(PAGE_W * 0.005)
    draw_text_centered(draw, "ASSIGNMENT", y_title2, f_title2, NAVY)

    # Bottom banner text
    f_label = get_font(int(PAGE_W * 0.026), bold=True)
    f_value = get_font(int(PAGE_W * 0.030), bold=True)

    # Y coordinates inside bottom navy band
    base_y = int(PAGE_H * 0.745)
    line_gap = int(PAGE_W * 0.062)

    left_x = int(PAGE_W * 0.10)

    # SUBMITTED BY
    draw.text((left_x, base_y), "SUBMITTED BY:-", font=f_label, fill=GOLD)
    draw.text((left_x, base_y + int(PAGE_W * 0.030)),
              "MUHAMMAD HUSSAIN USMAN", font=f_value, fill=WHITE)

    # ROLL NO
    y2 = base_y + line_gap + int(PAGE_W * 0.020)
    draw.text((left_x, y2), "ROLL NO:-", font=f_label, fill=GOLD)
    draw.text((left_x, y2 + int(PAGE_W * 0.030)),
              "2026(S)GA-41", font=f_value, fill=WHITE)

    # SECTION
    y3 = y2 + line_gap + int(PAGE_W * 0.020)
    draw.text((left_x, y3), "SECTION:-", font=f_label, fill=GOLD)
    draw.text((left_x, y3 + int(PAGE_W * 0.030)),
              "GAMING & ANIMATION (A)", font=f_value, fill=WHITE)


def build_cover_image():
    img = Image.new("RGB", (PAGE_W, PAGE_H), WHITE)

    # Background building first
    add_building_background(img)

    # Decorative banners
    draw_curved_banner_top(img)
    draw_curved_banner_bottom(img)

    # Logo
    add_logo(img)

    # Text
    add_text_content(img)

    img.save(COVER_PNG, "PNG", dpi=(DPI, DPI))
    print(f"Saved {COVER_PNG} ({img.size})")


def build_docx():
    from docx import Document
    from docx.shared import Inches, Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH

    doc = Document()

    # Zero margins so the cover image fills the page
    for section in doc.sections:
        section.top_margin = Cm(0)
        section.bottom_margin = Cm(0)
        section.left_margin = Cm(0)
        section.right_margin = Cm(0)
        section.header_distance = Cm(0)
        section.footer_distance = Cm(0)
        section.page_height = Cm(29.7)
        section.page_width = Cm(21.0)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    run = p.add_run()
    run.add_picture(COVER_PNG, width=Cm(21.0))

    out = os.path.join(OUT_DIR, "SQL_Assignment_Cover.docx")
    doc.save(out)
    print(f"Saved {out}")
    return out


if __name__ == "__main__":
    download_assets()
    build_cover_image()
    build_docx()
