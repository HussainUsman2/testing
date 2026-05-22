"""
Generate a native Word cover page (SQL_Assignment_Cover.docx) with REAL Word
shapes, editable text, and overlay graphics - matching the UET Lahore design.

Components (all native Word objects, not a flattened image):
  - Top wavy navy banner with vertical architectural line pattern
  - UET logo (image)
  - University name lines (editable text)
  - "ARCT LAB - BS GAMING & ANIMATION" boxed subtitle (editable)
  - Faded UET building photo as background
  - "SQL" + "ASSIGNMENT" big titles (editable)
  - Bottom wavy navy banner with vertical lines
  - Submitted-by / Roll No / Section block (editable)
"""

import os
from PIL import Image, ImageEnhance, ImageFilter

from docx import Document
from docx.shared import Cm, Pt, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsmap
from docx.oxml import OxmlElement
from lxml import etree

OUT_DIR = "/projects/sandbox/testing"
LOGO_PATH = os.path.join(OUT_DIR, "uet_logo.png")
BUILDING_PATH = os.path.join(OUT_DIR, "uet_building.jpg")
BUILDING_FADED = os.path.join(OUT_DIR, "uet_building_faded.png")
TOP_BANNER_PNG = os.path.join(OUT_DIR, "top_banner.png")
BOTTOM_BANNER_PNG = os.path.join(OUT_DIR, "bottom_banner.png")
OUT_DOCX = os.path.join(OUT_DIR, "SQL_Assignment_Cover.docx")

# A4 page in cm
PAGE_W_CM = 21.0
PAGE_H_CM = 29.7

NAVY_HEX = "182F5F"
GOLD_HEX = "D4AF37"
WHITE_HEX = "FFFFFF"


# ---------------------------------------------------------------------------
# Helper: build the wavy banner PNGs (navy with thin vertical white lines)
# These are placed as floating images "behind text" so the rest of the cover
# stays fully editable in Word.
# ---------------------------------------------------------------------------
def build_banner_pngs():
    import math
    from PIL import Image, ImageDraw

    NAVY = (24, 47, 95)
    NAVY_LIGHT = (40, 70, 130)
    GOLD = (212, 175, 55)

    # ---- Top banner ----
    W, H = 2480, 700  # high resolution, will be scaled down in Word
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Light back wave
    pts = []
    for x in range(0, W + 1, 4):
        t = x / W
        y = H * (0.55 + 0.40 * math.sin(math.pi * t * 1.2))
        pts.append((x, y))
    pts += [(W, 0), (0, 0)]
    draw.polygon(pts, fill=NAVY_LIGHT + (220,))

    # Main navy curve
    pts2 = []
    for x in range(0, W + 1, 4):
        t = x / W
        y = H * (0.40 + 0.50 * math.cos(math.pi * t))
        pts2.append((x, y))
    pts2 += [(W, 0), (0, 0)]
    draw.polygon(pts2, fill=NAVY + (255,))

    # Vertical architectural lines - clipped to navy region
    line_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(line_layer)
    for x in range(0, W, 22):
        ld.line([(x, 0), (x, H)], fill=(255, 255, 255, 38), width=2)
    for x in range(0, W, 110):
        ld.line([(x, 0), (x, H)], fill=(255, 255, 255, 70), width=3)

    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    pts3 = []
    for x in range(0, W + 1, 4):
        t = x / W
        y = H * (0.40 + 0.50 * math.cos(math.pi * t))
        pts3.append((x, y))
    pts3 += [(W, 0), (0, 0)]
    md.polygon(pts3, fill=255)
    img.paste(line_layer, (0, 0), mask)

    # Gold accent line along bottom edge of navy curve
    line_pts = []
    for x in range(0, W + 1, 3):
        t = x / W
        y = H * (0.40 + 0.50 * math.cos(math.pi * t))
        line_pts.append((x, y))
    draw.line(line_pts, fill=GOLD + (255,), width=4)

    img.save(TOP_BANNER_PNG, "PNG")

    # ---- Bottom banner (mirror style) ----
    W2, H2 = 2480, 1100
    img2 = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(img2)

    # Light wave at top of bottom band
    pts = []
    for x in range(0, W2 + 1, 4):
        t = x / W2
        y = 200 + 160 * math.sin(math.pi * t * 1.3)
        pts.append((x, y))
    pts += [(W2, H2), (0, H2)]
    d2.polygon(pts, fill=NAVY_LIGHT + (200,))

    # Main navy band
    pts = []
    for x in range(0, W2 + 1, 4):
        t = x / W2
        y = 290 + 90 * math.cos(math.pi * t * 0.9)
        pts.append((x, y))
    pts += [(W2, H2), (0, H2)]
    d2.polygon(pts, fill=NAVY + (255,))

    # Vertical lines on bottom band (architectural windows feel)
    line_layer2 = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    ld2 = ImageDraw.Draw(line_layer2)
    for x in range(0, W2, 22):
        ld2.line([(x, 0), (x, H2)], fill=(255, 255, 255, 38), width=2)
    for x in range(0, W2, 110):
        ld2.line([(x, 0), (x, H2)], fill=(255, 255, 255, 70), width=3)

    mask2 = Image.new("L", (W2, H2), 0)
    md2 = ImageDraw.Draw(mask2)
    pts4 = []
    for x in range(0, W2 + 1, 4):
        t = x / W2
        y = 290 + 90 * math.cos(math.pi * t * 0.9)
        pts4.append((x, y))
    pts4 += [(W2, H2), (0, H2)]
    md2.polygon(pts4, fill=255)
    img2.paste(line_layer2, (0, 0), mask2)

    # Gold accent on top edge
    line_pts = []
    for x in range(0, W2 + 1, 3):
        t = x / W2
        y = 290 + 90 * math.cos(math.pi * t * 0.9)
        line_pts.append((x, y))
    d2.line(line_pts, fill=GOLD + (255,), width=4)

    img2.save(BOTTOM_BANNER_PNG, "PNG")


# ---------------------------------------------------------------------------
# Build a faded version of the UET building image (so text stays readable)
# ---------------------------------------------------------------------------
def build_faded_building():
    if not os.path.exists(BUILDING_PATH):
        return False
    b = Image.open(BUILDING_PATH).convert("RGB")
    # Lighten by blending with white
    fade = Image.new("RGB", b.size, (255, 255, 255))
    b = Image.blend(b, fade, 0.65)  # 65% white blend = very faded
    b = b.filter(ImageFilter.GaussianBlur(radius=1.5))
    # Slight beige tint
    r, g, bl = b.split()
    r = r.point(lambda v: min(255, int(v * 1.02)))
    g = g.point(lambda v: min(255, int(v * 1.00)))
    bl = bl.point(lambda v: min(255, int(v * 0.95)))
    b = Image.merge("RGB", (r, g, bl))
    b.save(BUILDING_FADED, "PNG")
    return True


# ---------------------------------------------------------------------------
# XML helpers for floating images (behind text)
# ---------------------------------------------------------------------------
def cm_to_emu(cm):
    return int(cm * 360000)


def make_floating_anchor(rid, cx_emu, cy_emu, x_emu, y_emu, behind=True, name="Pic"):
    """Build a w:drawing/wp:anchor XML element for a floating picture.

    behind=True puts it behind text so editable text appears on top.
    Position is absolute from page (top-left corner).
    """
    z = "0" if behind else "100"
    behind_attr = "1" if behind else "0"

    xml = f'''
    <w:drawing xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
               xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
               xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
               xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"
               xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
      <wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="{z}"
                 behindDoc="{behind_attr}" locked="0" layoutInCell="1" allowOverlap="1">
        <wp:simplePos x="0" y="0"/>
        <wp:positionH relativeFrom="page">
          <wp:posOffset>{x_emu}</wp:posOffset>
        </wp:positionH>
        <wp:positionV relativeFrom="page">
          <wp:posOffset>{y_emu}</wp:posOffset>
        </wp:positionV>
        <wp:extent cx="{cx_emu}" cy="{cy_emu}"/>
        <wp:effectExtent l="0" t="0" r="0" b="0"/>
        <wp:wrapNone/>
        <wp:docPr id="{abs(hash(name)) % 100000}" name="{name}"/>
        <wp:cNvGraphicFramePr>
          <a:graphicFrameLocks noChangeAspect="1"/>
        </wp:cNvGraphicFramePr>
        <a:graphic>
          <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
            <pic:pic>
              <pic:nvPicPr>
                <pic:cNvPr id="{abs(hash(name + 'p')) % 100000}" name="{name}"/>
                <pic:cNvPicPr/>
              </pic:nvPicPr>
              <pic:blipFill>
                <a:blip r:embed="{rid}"/>
                <a:stretch><a:fillRect/></a:stretch>
              </pic:blipFill>
              <pic:spPr>
                <a:xfrm>
                  <a:off x="0" y="0"/>
                  <a:ext cx="{cx_emu}" cy="{cy_emu}"/>
                </a:xfrm>
                <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
              </pic:spPr>
            </pic:pic>
          </a:graphicData>
        </a:graphic>
      </wp:anchor>
    </w:drawing>
    '''
    return etree.fromstring(xml)


def add_floating_image(paragraph, image_path, width_cm, height_cm, x_cm, y_cm,
                       behind=True, name="Pic"):
    """Add a floating image anchored to the page at (x_cm, y_cm)."""
    run = paragraph.add_run()
    # First add as inline so python-docx creates the relationship/part
    inline_pic = run.add_picture(image_path, width=Cm(width_cm), height=Cm(height_cm))
    # The above creates a w:drawing with wp:inline. We need to swap it for wp:anchor.
    drawing = run._r.findall(qn('w:drawing'))[-1]
    inline = drawing.find(qn('wp:inline'),
                          namespaces={'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'})
    # Get the rId from the blip
    blip = drawing.find('.//' + '{http://schemas.openxmlformats.org/drawingml/2006/main}blip')
    rid = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')

    # Replace the drawing with an anchor-based one
    run._r.remove(drawing)
    new_drawing = make_floating_anchor(
        rid,
        cm_to_emu(width_cm), cm_to_emu(height_cm),
        cm_to_emu(x_cm), cm_to_emu(y_cm),
        behind=behind,
        name=name,
    )
    run._r.append(new_drawing)


# ---------------------------------------------------------------------------
# Build the document
# ---------------------------------------------------------------------------
def build_docx():
    doc = Document()

    # Set font defaults
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)

    # Page setup: A4, zero margins
    section = doc.sections[0]
    section.page_width = Cm(PAGE_W_CM)
    section.page_height = Cm(PAGE_H_CM)
    section.top_margin = Cm(0)
    section.bottom_margin = Cm(0)
    section.left_margin = Cm(0)
    section.right_margin = Cm(0)
    section.header_distance = Cm(0)
    section.footer_distance = Cm(0)

    # We will place all floating images and text on a single anchor paragraph.
    # Use one paragraph at top to host the anchored drawings.
    anchor_p = doc.add_paragraph()
    anchor_p.paragraph_format.space_before = Pt(0)
    anchor_p.paragraph_format.space_after = Pt(0)

    # ---- Floating image: TOP BANNER (full width, behind text) ----
    # Banner spans full width, anchored at top
    add_floating_image(
        anchor_p, TOP_BANNER_PNG,
        width_cm=PAGE_W_CM, height_cm=6.0,
        x_cm=0, y_cm=0,
        behind=True, name="TopBanner",
    )

    # ---- Floating image: UET LOGO ----
    if os.path.exists(LOGO_PATH):
        # Center logo near top: ~3cm wide, place at y=2.0cm
        logo_w = 3.2
        logo_h = 3.2
        logo_x = (PAGE_W_CM - logo_w) / 2
        add_floating_image(
            anchor_p, LOGO_PATH,
            width_cm=logo_w, height_cm=logo_h,
            x_cm=logo_x, y_cm=1.6,
            behind=False, name="Logo",
        )

    # ---- Floating image: FADED BUILDING BACKGROUND ----
    if os.path.exists(BUILDING_FADED):
        # Mid section background, behind text
        bg_w = PAGE_W_CM * 0.95
        bg_h = 11.0
        bg_x = (PAGE_W_CM - bg_w) / 2
        add_floating_image(
            anchor_p, BUILDING_FADED,
            width_cm=bg_w, height_cm=bg_h,
            x_cm=bg_x, y_cm=8.5,
            behind=True, name="Building",
        )

    # ---- Floating image: BOTTOM BANNER (full width, behind text) ----
    add_floating_image(
        anchor_p, BOTTOM_BANNER_PNG,
        width_cm=PAGE_W_CM, height_cm=9.0,
        x_cm=0, y_cm=PAGE_H_CM - 9.0,
        behind=True, name="BottomBanner",
    )

    # =========================================================================
    # Now add EDITABLE TEXT on top of the graphics
    # =========================================================================
    # We use empty paragraphs to push text to the right vertical positions,
    # then add real text paragraphs for the university name, subtitle, title,
    # and bottom info block. They sit on top because the images are behindDoc=1.

    def add_blank_lines(n, size_pt=12):
        for _ in range(n):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run("")
            r.font.size = Pt(size_pt)

    def add_text(text, size_pt, bold=True, color_hex=NAVY_HEX,
                 align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0,
                 font_name='Calibri'):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        run = p.add_run(text)
        run.bold = bold
        run.font.size = Pt(size_pt)
        run.font.color.rgb = RGBColor.from_string(color_hex)
        run.font.name = font_name
        return p

    # Push down past logo (logo top ~1.6cm, height 3.2cm => bottom ~4.8cm)
    # Top banner is 6cm. So start text at ~5.0cm. Use blank lines.
    # 1 line at 12pt ≈ 0.42cm. Need ~5cm => ~12 lines, but we need precise
    # positioning. Easier: use one paragraph with custom spacing.
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(0)
    sr = spacer.add_run("")
    sr.font.size = Pt(1)
    # Add explicit spacing equivalent to ~5.0cm using line height
    spacer.paragraph_format.line_spacing = Pt(135)  # ~4.7cm

    # University name (two lines)
    add_text("UNIVERSITY OF ENGINEERING", size_pt=22, bold=True,
             color_hex=NAVY_HEX, space_after=0)
    add_text("AND TECHNOLOGY, LAHORE", size_pt=22, bold=True,
             color_hex=NAVY_HEX, space_after=8)

    # ARCT LAB subtitle - put inside a bordered paragraph (single-cell table for borders)
    sub_table = doc.add_table(rows=1, cols=1)
    sub_table.alignment = 1  # WD_TABLE_ALIGNMENT.CENTER = 1
    sub_table.autofit = False
    cell = sub_table.cell(0, 0)
    cell.width = Cm(11.5)
    # Set border via XML
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_borders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        b = OxmlElement(f'w:{edge}')
        b.set(qn('w:val'), 'single')
        b.set(qn('w:sz'), '12')  # 1.5pt
        b.set(qn('w:color'), NAVY_HEX)
        tc_borders.append(b)
    tc_pr.append(tc_borders)
    # Set cell width explicitly
    tc_w = OxmlElement('w:tcW')
    tc_w.set(qn('w:w'), str(int(11.5 * 567)))  # twips
    tc_w.set(qn('w:type'), 'dxa')
    tc_pr.append(tc_w)

    para = cell.paragraphs[0]
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_before = Pt(2)
    para.paragraph_format.space_after = Pt(2)
    run = para.add_run("ARCT LAB - BS GAMING & ANIMATION")
    run.bold = True
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor.from_string(NAVY_HEX)
    run.font.name = 'Calibri'

    # Center the table by setting tblPr indentation
    tbl_pr = sub_table._tbl.find(qn('w:tblPr'))
    jc = OxmlElement('w:jc')
    jc.set(qn('w:val'), 'center')
    tbl_pr.append(jc)

    # Spacer before big title
    sp2 = doc.add_paragraph()
    sp2.paragraph_format.space_before = Pt(0)
    sp2.paragraph_format.space_after = Pt(0)
    sp2r = sp2.add_run("")
    sp2r.font.size = Pt(1)
    sp2.paragraph_format.line_spacing = Pt(60)

    # Big SQL title
    add_text("SQL", size_pt=110, bold=True, color_hex=NAVY_HEX, space_after=0)
    add_text("ASSIGNMENT", size_pt=72, bold=True, color_hex=NAVY_HEX, space_after=0)

    # Spacer to push the submitted-by block into the bottom navy banner
    sp3 = doc.add_paragraph()
    sp3.paragraph_format.space_before = Pt(0)
    sp3.paragraph_format.space_after = Pt(0)
    sp3r = sp3.add_run("")
    sp3r.font.size = Pt(1)
    sp3.paragraph_format.line_spacing = Pt(150)

    # ---- Submitted-by block (left aligned, on top of bottom navy banner) ----
    # Use a 1-col table to provide left padding
    info_table = doc.add_table(rows=1, cols=1)
    info_table.autofit = False
    info_cell = info_table.cell(0, 0)
    # Left margin on cell to push text in from page edge
    tc_pr2 = info_cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement('w:tcMar')
    left_mar = OxmlElement('w:left')
    left_mar.set(qn('w:w'), str(int(2.0 * 567)))  # 2cm left padding
    left_mar.set(qn('w:type'), 'dxa')
    tc_mar.append(left_mar)
    tc_pr2.append(tc_mar)
    tc_w2 = OxmlElement('w:tcW')
    tc_w2.set(qn('w:w'), str(int(PAGE_W_CM * 567)))
    tc_w2.set(qn('w:type'), 'dxa')
    tc_pr2.append(tc_w2)

    def add_info_line(cell, label, value, first=False):
        # Label paragraph (gold)
        p_lbl = cell.add_paragraph() if not first else cell.paragraphs[0]
        p_lbl.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_lbl.paragraph_format.space_before = Pt(6 if not first else 0)
        p_lbl.paragraph_format.space_after = Pt(0)
        r1 = p_lbl.add_run(label)
        r1.bold = True
        r1.font.size = Pt(13)
        r1.font.color.rgb = RGBColor.from_string(GOLD_HEX)
        r1.font.name = 'Calibri'

        # Value paragraph (white)
        p_val = cell.add_paragraph()
        p_val.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_val.paragraph_format.space_before = Pt(0)
        p_val.paragraph_format.space_after = Pt(2)
        r2 = p_val.add_run(value)
        r2.bold = True
        r2.font.size = Pt(16)
        r2.font.color.rgb = RGBColor.from_string(WHITE_HEX)
        r2.font.name = 'Calibri'

    add_info_line(info_cell, "SUBMITTED BY:-", "MUHAMMAD HUSSAIN USMAN", first=True)
    add_info_line(info_cell, "ROLL NO:-", "2026(S)GA-41")
    add_info_line(info_cell, "SECTION:-", "GAMING & ANIMATION (A)")

    # Remove borders on the info table
    for row in info_table.rows:
        for c in row.cells:
            tcpr = c._tc.get_or_add_tcPr()
            tcb = OxmlElement('w:tcBorders')
            for edge in ('top', 'left', 'bottom', 'right'):
                b = OxmlElement(f'w:{edge}')
                b.set(qn('w:val'), 'nil')
                tcb.append(b)
            tcpr.append(tcb)

    doc.save(OUT_DOCX)
    print(f"Saved {OUT_DOCX}")


if __name__ == "__main__":
    print("Building banner PNGs...")
    build_banner_pngs()
    print("Building faded building...")
    build_faded_building()
    print("Building DOCX...")
    build_docx()
    print("Done.")
