from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


OUTPUT = Path(__file__).with_name("BGB_Field_Debt_Redesign_2025.pptx")

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

BG = RGBColor(0xF5, 0xF7, 0xFB)
NAVY = RGBColor(0x10, 0x23, 0x3C)
INK = RGBColor(0x1F, 0x32, 0x49)
TEXT = RGBColor(0x47, 0x57, 0x69)
MUTED = RGBColor(0x7B, 0x88, 0x99)
LIGHT_LINE = RGBColor(0xD9, 0xE3, 0xEE)
GREEN = RGBColor(0x1B, 0xB9, 0x80)
GREEN_SOFT = RGBColor(0xDE, 0xF6, 0xEC)
BLUE = RGBColor(0x2D, 0x74, 0xDA)
BLUE_SOFT = RGBColor(0xE8, 0xF0, 0xFF)
AMBER = RGBColor(0xF4, 0xA3, 0x40)
AMBER_SOFT = RGBColor(0xFC, 0xEF, 0xDE)
GRAY = RGBColor(0x9C, 0xAB, 0xBA)
GRAY_SOFT = RGBColor(0xEC, 0xF0, 0xF5)
FOOTER = RGBColor(0x0D, 0x1C, 0x31)

FONT_HEAD = "Aptos Display"
FONT_BODY = "Aptos"


DELIVERY_HIGHLIGHTS = [
    {
        "index": "01",
        "title": "Dialer Allocation",
        "accent": BLUE,
        "bullets": [
            "Daily high-value debt field account allocation",
            "Balanced agent distribution for outreach",
            "Excluding previously dialed accounts daily",
        ],
    },
    {
        "index": "02",
        "title": "Master-Sub Court Alignment",
        "accent": GREEN,
        "bullets": [
            "Added sub-court mapping structure",
            "Ensured master/sub-court mapping for address accuracy",
            "Updated Scotland report with a sub-court filter",
        ],
    },
    {
        "index": "03",
        "title": "COT Reversal",
        "accent": AMBER,
        "bullets": [
            "COT outcome monitoring across the portfolio",
            "Flagged live accounts for revalidation",
            "Vacant team reassessed and updated outcomes",
            "Cases progressed further to warrant stage",
        ],
    },
    {
        "index": "04",
        "title": "Third-Party Performance",
        "accent": RGBColor(0x12, 0xB3, 0xA2),
        "bullets": [
            "Third-party performance monitoring framework",
            "Operational activity tracking for Seeka and SMS",
            "KPI evaluation across acceptance, attendance, and resolution",
        ],
    },
]

ONBOARDING_STAGES = [
    {
        "label": "Completed",
        "color": GREEN,
        "caption": "Now live",
        "bullets": [
            "SFTP connectivity validated",
            "Electricity booking file framework created",
            "Import scripts implemented",
            "RVP file generation updated",
            "Recall and RVP test files prepared",
        ],
    },
    {
        "label": "In\nprogress",
        "color": AMBER,
        "caption": "Current focus",
        "bullets": [
            "Allocation strategy configuration",
            "Booking file validation testing",
            "SIKA ingestion testing",
            "RVP and Recall processing validation",
        ],
    },
    {
        "label": "Pipeline",
        "color": GRAY,
        "caption": "Next to scale",
        "bullets": [
            "MOP process implementation",
            "Warrant reporting update for additional MOP",
            "Booking form alignment with SEEKA",
            "Workflow updates for Recall / COA",
            "3rd party / field change form MOP integration",
        ],
    },
]

METRICS = [
    ("Accounts dialed", "163", "", GREEN),
    ("Debt value", "GBP 7.68M", "", BLUE),
    ("Recovered", "GBP 30,745", "", AMBER),
    ("SAP", "427 total", "424 to warrant", GREEN),
    ("Ensek", "120 total", "115 to warrant", BLUE),
]


def set_no_line(shape):
    shape.line.fill.background()


def add_textbox(slide, x, y, w, h, text, size, color, bold=False, font=FONT_BODY,
                align=PP_ALIGN.LEFT, line_spacing=1.05, margin=0.0):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(margin)
    tf.margin_right = Inches(margin)
    tf.margin_top = Inches(0)
    tf.margin_bottom = Inches(0)
    tf.vertical_anchor = MSO_ANCHOR.TOP
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.runs[0]
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return box


def add_bullets(slide, x, y, w, h, bullets, size=10, color=TEXT, line_spacing=1.18):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.TOP
    for idx, bullet in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.text = f"• {bullet}"
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = line_spacing
        run = p.runs[0]
        run.font.name = FONT_BODY
        run.font.size = Pt(size)
        run.font.color.rgb = color
    return box


def add_circle(slide, x, y, d, color, transparency=0.0):
    shape = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.fill.transparency = transparency
    set_no_line(shape)
    return shape


def add_line(slide, x1, y1, x2, y2, color, width=1.25, transparency=0.0):
    line = slide.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    line.line.color.rgb = color
    line.line.width = Pt(width)
    line.line.transparency = transparency
    return line


def add_pill(slide, x, y, w, h, text, fill, font_color, border=None, font_size=10):
    pill = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
        Inches(x),
        Inches(y),
        Inches(w),
        Inches(h),
    )
    pill.adjustments[0] = 0.5
    pill.fill.solid()
    pill.fill.fore_color.rgb = fill
    if border:
        pill.line.color.rgb = border
        pill.line.width = Pt(1.1)
    else:
        set_no_line(pill)
    tf = pill.text_frame
    tf.clear()
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.name = FONT_BODY
    run.font.size = Pt(font_size)
    run.font.bold = True
    run.font.color.rgb = font_color
    return pill


def add_highlight_module(slide, x, y, w, h, module):
    accent = module["accent"]
    add_textbox(
        slide,
        x,
        y - 0.08,
        0.55,
        0.45,
        module["index"],
        26,
        RGBColor(
            min(accent[0] + 130, 255),
            min(accent[1] + 130, 255),
            min(accent[2] + 130, 255),
        ),
        bold=True,
        font=FONT_HEAD,
    )
    add_circle(slide, x + 0.08, y + 0.21, 0.15, accent)
    add_line(slide, x + 0.155, y + 0.44, x + 0.155, y + h - 0.06, accent, width=1.2, transparency=0.2)
    add_textbox(slide, x + 0.30, y, w - 0.30, 0.36, module["title"], 15, INK, bold=True, font=FONT_HEAD)
    add_textbox(slide, x + 0.30, y + 0.35, w - 0.30, 0.16, "DELIVERY STREAM", 7.5, accent, bold=True)
    add_line(slide, x + 0.30, y + 0.55, x + w - 0.05, y + 0.55, LIGHT_LINE, width=1.0)
    add_bullets(slide, x + 0.30, y + 0.67, w - 0.15, h - 0.72, module["bullets"], size=9.4)


def add_stage(slide, x, y, arrow_w, arrow_h, text_x, text_w, stage):
    arrow = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.DOWN_ARROW,
        Inches(x),
        Inches(y),
        Inches(arrow_w),
        Inches(arrow_h),
    )
    arrow.fill.solid()
    arrow.fill.fore_color.rgb = stage["color"]
    set_no_line(arrow)
    tf = arrow.text_frame
    tf.clear()
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = stage["label"]
    run.font.name = FONT_HEAD
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    add_textbox(slide, text_x, y + 0.01, text_w, 0.18, stage["caption"], 8, stage["color"], bold=True)
    add_bullets(slide, text_x, y + 0.21, text_w, arrow_h - 0.05, stage["bullets"], size=9.4)


def add_metric(slide, x, y, w, label, value, subvalue, accent):
    add_line(slide, x, y - 0.06, x + 0.36, y - 0.06, accent, width=2.5)
    add_textbox(slide, x, y, w, 0.16, label.upper(), 8, RGBColor(0xB6, 0xC4, 0xD7), bold=True)
    add_textbox(slide, x, y + 0.18, w, 0.34, value, 18, RGBColor(0xFF, 0xFF, 0xFF), bold=True, font=FONT_HEAD)
    if subvalue:
        add_textbox(slide, x, y + 0.57, w, 0.16, subvalue.upper(), 8.2, RGBColor(0xA5, 0xB4, 0xC5))


def build_slide(slide):
    background = slide.background.fill
    background.solid()
    background.fore_color.rgb = BG

    add_circle(slide, 10.95, -0.30, 2.20, GREEN, transparency=0.82)
    add_circle(slide, 11.65, 0.45, 1.30, BLUE, transparency=0.86)
    add_circle(slide, -0.60, 5.95, 2.00, BLUE, transparency=0.88)
    add_circle(slide, 0.30, 6.35, 1.20, AMBER, transparency=0.84)

    add_pill(slide, 0.62, 0.32, 1.70, 0.34, "FIELD OPERATIONS", BLUE_SOFT, BLUE, font_size=9)
    add_pill(slide, 10.80, 0.34, 1.85, 0.34, "JUN 2025 REFRESH", RGBColor(0xFF, 0xFF, 0xFF), NAVY, border=LIGHT_LINE, font_size=9)

    add_textbox(slide, 0.62, 0.68, 4.50, 0.55, "BGB Field Debt", 27, NAVY, bold=True, font=FONT_HEAD)
    add_textbox(
        slide,
        0.62,
        1.10,
        7.60,
        0.35,
        "Field collection workflow improvements in Jun-25 to enable analytics-driven field operations",
        11.5,
        MUTED,
    )
    add_textbox(
        slide,
        9.20,
        0.86,
        3.45,
        0.54,
        "Reframed as a cleaner editorial slide with smart-art style onboarding flow and open-layout delivery streams.",
        9.5,
        TEXT,
    )

    add_textbox(slide, 0.65, 1.67, 2.20, 0.25, "DELIVERY HIGHLIGHTS", 9, BLUE, bold=True)
    add_line(slide, 0.65, 1.93, 7.78, 1.93, LIGHT_LINE, width=1.1)

    add_highlight_module(slide, 0.78, 2.08, 2.85, 1.55, DELIVERY_HIGHLIGHTS[0])
    add_highlight_module(slide, 3.95, 2.08, 3.20, 1.55, DELIVERY_HIGHLIGHTS[1])
    add_highlight_module(slide, 0.78, 3.88, 2.95, 1.72, DELIVERY_HIGHLIGHTS[2])
    add_highlight_module(slide, 3.95, 3.88, 3.15, 1.72, DELIVERY_HIGHLIGHTS[3])

    add_textbox(slide, 8.18, 1.67, 2.40, 0.25, "SEEKA ONBOARDING", 9, GREEN, bold=True)
    add_line(slide, 8.18, 1.93, 12.63, 1.93, LIGHT_LINE, width=1.1)
    add_textbox(
        slide,
        8.18,
        2.02,
        4.30,
        0.28,
        "A staged rollout view replaces the old status list for a faster executive read.",
        9,
        MUTED,
    )
    add_line(slide, 9.02, 2.45, 9.02, 5.62, LIGHT_LINE, width=1.35)
    add_stage(slide, 8.26, 2.30, 1.55, 1.08, 9.96, 2.42, ONBOARDING_STAGES[0])
    add_stage(slide, 8.26, 3.57, 1.55, 1.08, 9.96, 2.42, ONBOARDING_STAGES[1])
    add_stage(slide, 8.26, 4.83, 1.55, 1.08, 9.96, 2.42, ONBOARDING_STAGES[2])

    footer = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.RECTANGLE, Inches(0), Inches(6.23), SLIDE_W, Inches(1.27)
    )
    footer.fill.solid()
    footer.fill.fore_color.rgb = FOOTER
    set_no_line(footer)

    add_textbox(slide, 0.62, 6.42, 1.25, 0.18, "IMPACT", 9, GREEN, bold=True)
    add_textbox(slide, 0.62, 6.62, 1.45, 0.18, "Operational output", 8.3, RGBColor(0x8F, 0xA0, 0xB7))

    x_positions = [2.00, 3.95, 5.95, 8.00, 10.35]
    widths = [1.45, 1.55, 1.60, 1.80, 1.75]
    for idx, (metric, x, w) in enumerate(zip(METRICS, x_positions, widths)):
        if idx:
            add_line(slide, x - 0.26, 6.40, x - 0.26, 7.23, RGBColor(0x1D, 0x2D, 0x47), width=1.0)
        add_metric(slide, x, 6.45, w, *metric)


def main():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    build_slide(slide)
    prs.save(OUTPUT)
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
