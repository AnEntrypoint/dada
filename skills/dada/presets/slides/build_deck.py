#!/usr/bin/env python3
"""DADA slides preset: one deck.json -> an editable .pptx (native text, shapes, pictures) and a .pdf.

Both outputs come from the same scene (a list of rectangles, text boxes and pictures in inches), so the
PowerPoint and the PDF cannot drift apart. The PDF is the HTML rendering printed by Chrome or Edge.

    python build_deck.py deck.json --out out/ [--chrome "C:/Program Files/Google/Chrome/Application/chrome.exe"]

Needs: python-pptx, Pillow; Chrome or Edge for the PDF. Fonts: the theme's font (default Segoe UI, falling back
to Arial); the same name goes into the pptx and the CSS.
"""
import argparse, base64, html, json, mimetypes, os, subprocess, sys
from pathlib import Path

W, H = 13.333, 7.5  # inches, 16:9


# ---------------------------------------------------------------- scene helpers
def rect(x, y, w, h, fill=None, line=None, lw=0.01, radius=0.0):
    return dict(t="rect", x=x, y=y, w=w, h=h, fill=fill, line=line, lw=lw, radius=radius)

def text(x, y, w, h, paras, size=18, color="#ffffff", bold=False, align="l", anchor="t", font=None, spacing=1.12, caps=False, mono=False):
    """paras: str or list of str / (str, {overrides}) ; overrides: size,color,bold,space_after"""
    if isinstance(paras, str):
        paras = [paras]
    return dict(t="text", x=x, y=y, w=w, h=h, paras=paras, size=size, color=color, bold=bold, align=align,
                anchor=anchor, font=font, spacing=spacing, caps=caps, mono=mono)

def poly(points, fill):
    """A filled polygon; points are (x, y) in inches."""
    return dict(t="poly", pts=points, fill=fill)

def mark(x, y, size, fill):
    """The Autheo A mark (from the site favicon, a 32-unit box), as two polygons."""
    k = size / 32.0
    P = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
    return [poly(P([(3, 26), (14, 5), (19, 5), (29, 26), (22, 26), (16.5, 14), (11, 26)]), fill),
            poly(P([(14, 23), (19, 23), (19, 28), (14, 28)]), fill)]

def pic(x, y, w, h, path, fit="contain", frame=None, top=False):
    return dict(t="pic", x=x, y=y, w=w, h=h, path=path, fit=fit, frame=frame, top=top)


# ---------------------------------------------------------------- layouts
def chrome(theme, n, total, kicker, title, accent):
    """Common frame: background, accent bar, kicker, title, footer."""
    c = theme["colors"]
    out = [rect(0, 0, W, H, fill=c["bg"])]
    out.append(rect(0, 0, 0.16, H, fill=accent))
    if kicker:
        out.append(text(0.75, 0.42, 9, 0.3, kicker, size=12, color=accent, bold=True, caps=True))
    if title:
        out.append(text(0.75, 0.72, 11.0, 1.0, title, size=32, color=c["text"], bold=True, anchor="t", spacing=1.0))
    out += mark(12.05, 0.42, 0.5, accent)
    out.append(text(0.75, 7.08, 8, 0.3, theme["footer"], size=10, color=c["dim"]))
    out.append(text(11.6, 7.08, 1.0, 0.3, f"{n} / {total}", size=10, color=c["dim"], align="r"))
    return out

def L_title(s, theme, n, total):
    c = theme["colors"]; a = c[s.get("accent", "brand")]
    out = [rect(0, 0, W, H, fill=c["bg"])]
    # brand mark: stylised A built from rectangles/polygon-free shapes (simple blocks)
    out.append(rect(0, 0, 0.16, H, fill=a))
    out.append(rect(9.6, 0.9, 3.0, 3.0, fill=c["panel"], radius=0.2))
    out += mark(9.6 + 0.5, 0.9 + 0.5, 2.0, a)
    out.append(text(0.9, 1.5, 8.0, 0.4, s.get("kicker", ""), size=14, color=a, bold=True, caps=True))
    out.append(text(0.9, 1.95, 8.3, 2.4, s["title"], size=52, color=c["text"], bold=True, spacing=0.98))
    out.append(text(0.9, 4.6, 11.5, 1.2, s.get("subtitle", ""), size=21, color=c["dim"], spacing=1.25))
    # status chips along the bottom
    x = 0.9
    for label, key in s.get("chips", []):
        wch = 0.34 + 0.115 * len(label)
        out.append(rect(x, 6.25, wch, 0.46, fill=None, line=c[key], lw=0.025, radius=0.23))
        out.append(text(x, 6.25, wch, 0.46, label, size=12, color=c[key], bold=True, align="c", anchor="m"))
        x += wch + 0.18
    return out

def L_table(s, theme, n, total):
    c = theme["colors"]; a = c[s.get("accent", "brand")]
    out = chrome(theme, n, total, s.get("kicker"), s["title"], a)
    cols = s["cols"]; widths = s["widths"]; rows = s["rows"]
    x0, y0 = 0.75, 1.95
    rh = min(0.78, (6.8 - y0 - 0.5) / (len(rows) + 0.6))
    tw = sum(widths)
    out.append(rect(x0, y0, tw, 0.5, fill=c["panel2"]))
    x = x0
    for col, wd in zip(cols, widths):
        out.append(text(x + 0.18, y0, wd - 0.2, 0.5, col, size=12, color=c["dim"], bold=True, anchor="m", caps=True))
        x += wd
    y = y0 + 0.5
    for r in rows:
        out.append(rect(x0, y, tw, rh, fill=c["panel"]))
        out.append(rect(x0, y + rh - 0.012, tw, 0.012, fill=c["line"]))
        x = x0
        for i, (cell, wd) in enumerate(zip(r["cells"], widths)):
            if i == s.get("badge_col", -1):
                key = r.get("badge", "brand")
                bw = min(wd - 0.3, 0.3 + 0.1 * len(cell))
                out.append(rect(x + 0.18, y + rh / 2 - 0.2, bw, 0.4, fill=None, line=c[key], lw=0.022, radius=0.2))
                out.append(text(x + 0.18, y + rh / 2 - 0.2, bw, 0.4, cell, size=12, color=c[key], bold=True, align="c", anchor="m"))
            else:
                out.append(text(x + 0.18, y, wd - 0.3, rh, cell, size=s.get("size", 15), color=c["text"] if i == 0 else c["dim"],
                                bold=(i == 0), anchor="m", spacing=1.05))
            x += wd
        y += rh
    if s.get("note"):
        out.append(text(0.75, 6.55, 11.8, 0.45, s["note"], size=13, color=c["dim"]))
    return out

def L_stats(s, theme, n, total):
    c = theme["colors"]; a = c[s.get("accent", "brand")]
    out = chrome(theme, n, total, s.get("kicker"), s["title"], a)
    stats = s["stats"]; k = len(stats)
    gap = 0.3; cw = (11.8 - gap * (k - 1)) / k
    for i, st in enumerate(stats):
        x = 0.75 + i * (cw + gap); col = c[st.get("color", s.get("accent", "brand"))]
        out.append(rect(x, 2.0, cw, 2.15, fill=c["panel"], radius=0.12))
        out.append(rect(x, 2.0, cw, 0.07, fill=col))
        out.append(text(x, 2.2, cw, 1.2, st["value"], size=58, color=col, bold=True, align="c", anchor="m"))
        out.append(text(x + 0.15, 3.4, cw - 0.3, 0.6, st["label"], size=15, color=c["dim"], align="c", anchor="t"))
    bl = s.get("bullets", [])
    if bl:
        out.append(text(0.75, 4.5, 11.8, 2.3, [(b, {"space_after": 0.1}) for b in bl], size=19, color=c["text"], spacing=1.18))
    return out

def L_shot(s, theme, n, total):
    c = theme["colors"]; a = c[s.get("accent", "brand")]
    out = chrome(theme, n, total, s.get("kicker"), s["title"], a)
    side = s.get("side", [])
    px = 0.75; pw = s.get("pw", 8.0 if side else 11.8)
    ph = 4.5
    out.append(rect(px - 0.04, 1.96, pw + 0.08, ph + 0.08, fill=c["line"], radius=0.06))
    out.append(pic(px, 2.0, pw, ph, s["image"], frame=c["panel"], top=True))
    if s.get("caption"):
        out.append(text(px, 6.6, pw, 0.4, s["caption"], size=12, color=c["dim"]))
    if side:
        sx = px + pw + 0.3
        out.append(text(sx, 2.0, 12.58 - sx, 4.6, [(b, {"space_after": 0.16}) for b in side], size=s.get("side_size", 16), color=c["text"], spacing=1.18))
    return out

def L_shots2(s, theme, n, total):
    c = theme["colors"]; a = c[s.get("accent", "brand")]
    out = chrome(theme, n, total, s.get("kicker"), s["title"], a)
    for i, im in enumerate(s["images"]):
        x = 0.75 + i * 6.0
        out.append(rect(x - 0.04, 1.96, 5.8 + 0.08, 3.35 + 0.08, fill=c["line"], radius=0.06))
        out.append(pic(x, 2.0, 5.8, 3.35, im["path"], frame=c["panel"], top=True))
        out.append(text(x, 5.45, 5.8, 0.4, im["label"], size=14, color=c["text"], bold=True))
        out.append(text(x, 5.8, 5.8, 0.9, im["text"], size=13, color=c["dim"], spacing=1.12))
    return out

def L_cards(s, theme, n, total):
    c = theme["colors"]; a = c[s.get("accent", "brand")]
    out = chrome(theme, n, total, s.get("kicker"), s["title"], a)
    cards = s["cards"]; cols = s.get("cols", 3); rows = (len(cards) + cols - 1) // cols
    gap = 0.28; cw = (11.8 - gap * (cols - 1)) / cols
    ch = s.get("h") or (4.75 - gap * (rows - 1)) / rows
    for i, cd in enumerate(cards):
        x = 0.75 + (i % cols) * (cw + gap); y = 1.95 + (i // cols) * (ch + gap)
        col = c[cd.get("color", s.get("accent", "brand"))]
        out.append(rect(x, y, cw, ch, fill=c["panel"], radius=0.1))
        out.append(rect(x, y, 0.08, ch, fill=col))
        out.append(text(x + 0.3, y + 0.14, cw - 0.45, 0.45, cd["title"], size=18, color=c["text"], bold=True, anchor="m"))
        if cd.get("tag"):
            out.append(text(x + 0.3, y + 0.58, cw - 0.45, 0.3, cd["tag"], size=11, color=col, bold=True, caps=True))
        out.append(text(x + 0.3, y + (0.92 if cd.get("tag") else 0.66), cw - 0.5, ch - 1.0, cd["text"], size=cd.get("size", 14), color=c["dim"], spacing=1.14))
        if cd.get("url"):
            out.append(text(x + 0.3, y + ch - 0.5, cw - 0.45, 0.35, cd["url"], size=11, color=col, mono=True, anchor="m"))
    return out

def L_steps(s, theme, n, total):
    c = theme["colors"]; a = c[s.get("accent", "coral")]
    out = chrome(theme, n, total, s.get("kicker"), s["title"], a)
    steps = s["steps"]; k = len(steps); gap = 0.22; sw = (11.8 - gap * (k - 1)) / k
    for i, st in enumerate(steps):
        x = 0.75 + i * (sw + gap)
        out.append(rect(x, 2.0, sw, 2.35, fill=c["panel"], radius=0.1))
        out.append(rect(x + 0.22, 2.2, 0.5, 0.5, fill=a, radius=0.25))
        out.append(text(x + 0.22, 2.2, 0.5, 0.5, str(i + 1), size=16, color=c["bg"], bold=True, align="c", anchor="m"))
        out.append(text(x + 0.22, 2.82, sw - 0.4, 0.4, st["title"], size=16, color=c["text"], bold=True))
        out.append(text(x + 0.22, 3.22, sw - 0.4, 1.1, st["text"], size=13, color=c["dim"], spacing=1.1))
    if s.get("code"):
        out.append(rect(0.75, 4.65, 11.8, 1.15, fill=c["code"], radius=0.08))
        out.append(text(1.0, 4.65, 11.3, 1.15, s["code"], size=13, color=c.get("teal", c["brand"]), anchor="m", mono=True, spacing=1.25))
    if s.get("bullets"):
        out.append(text(0.75, 5.95, 11.8, 1.0, s["bullets"], size=15, color=c["dim"], spacing=1.15))
    return out

def L_closing(s, theme, n, total):
    c = theme["colors"]; a = c[s.get("accent", "brand")]
    out = chrome(theme, n, total, s.get("kicker"), s["title"], a)
    items = s["items"]; k = len(items); gap = 0.28; cw = (11.8 - gap * (k - 1)) / k
    for i, it in enumerate(items):
        x = 0.75 + i * (cw + gap); col = c[it.get("color", "brand")]
        out.append(rect(x, 2.0, cw, 3.7, fill=c["panel"], radius=0.1))
        out.append(rect(x, 2.0, cw, 0.07, fill=col))
        out.append(text(x + 0.3, 2.25, cw - 0.5, 0.4, it["when"], size=12, color=col, bold=True, caps=True))
        out.append(text(x + 0.3, 2.65, cw - 0.5, 0.9, it["title"], size=22, color=c["text"], bold=True, spacing=1.05))
        out.append(text(x + 0.3, 3.6, cw - 0.5, 2.0, it["text"], size=14, color=c["dim"], spacing=1.15))
    if s.get("line"):
        out.append(text(0.75, 6.0, 11.8, 0.8, s["line"], size=20, color=c["text"], bold=True, anchor="m"))
    return out


def L_transcript(s, theme, n, total):
    """A real tool run: short notes on the left, a terminal block on the right. Lines are (text, colour key)."""
    c = theme["colors"]; a = c[s.get("accent", "coral")]
    out = chrome(theme, n, total, s.get("kicker"), s["title"], a)
    side = s.get("side", [])
    out.append(text(0.75, 2.0, 3.9, 4.4, [(b, {"space_after": 0.16}) for b in side], size=15, color=c["text"], spacing=1.18))
    x0, y0, w, h = 4.95, 1.95, 7.65, 4.85
    out.append(rect(x0, y0, w, h, fill=c["code"], radius=0.1))
    out.append(rect(x0, y0, w, 0.38, fill=c["panel2"], radius=0.1))
    out.append(rect(x0, y0 + 0.2, w, 0.18, fill=c["panel2"]))
    for i, col in enumerate(("coral", "amber", "green")):
        out.append(rect(x0 + 0.2 + i * 0.26, y0 + 0.11, 0.16, 0.16, fill=c[col], radius=0.08))
    out.append(text(x0 + 1.1, y0, w - 1.3, 0.38, s.get("terminal_title", "autheo-mcp"), size=11, color=c["dim"], anchor="m", mono=True))
    paras = [(ln[0] if ln[0] else " ", {"color": c.get(ln[1], c["text"]) if len(ln) > 1 else c["text"], "space_after": 0.015}) for ln in s["lines"]]
    out.append(text(x0 + 0.3, y0 + 0.55, w - 0.5, h - 0.7, paras, size=s.get("size", 12), color=c["text"], mono=True, spacing=1.1))
    if s.get("caption"):
        out.append(text(x0, y0 + h + 0.08, w, 0.3, s["caption"], size=11, color=c["dim"]))
    return out

def L_links(s, theme, n, total):
    c = theme["colors"]; a = c[s.get("accent", "brand")]
    out = chrome(theme, n, total, s.get("kicker"), s["title"], a)
    rows = s["rows"]; cols = 2; per = (len(rows) + 1) // 2
    cw = 5.75; rh = min(0.72, 4.6 / per)
    for i, r in enumerate(rows):
        col = i // per; row = i % per
        x = 0.75 + col * (cw + 0.3); y = 1.95 + row * (rh + 0.1)
        k = c[r.get("color", s.get("accent", "brand"))]
        out.append(rect(x, y, cw, rh, fill=c["panel"], radius=0.08))
        out.append(rect(x, y, 0.07, rh, fill=k))
        out.append(text(x + 0.25, y, 2.0, rh, r["label"], size=15, color=c["text"], bold=True, anchor="m"))
        out.append(text(x + 2.2, y, cw - 2.35, rh, r["url"], size=13, color=k, anchor="m", mono=True))
    if s.get("line"):
        out.append(text(0.75, 6.45, 11.8, 0.5, s["line"], size=14, color=c["dim"]))
    return out

LAYOUTS = dict(transcript=L_transcript, links=L_links, title=L_title, table=L_table, stats=L_stats, shot=L_shot, shots2=L_shots2, cards=L_cards, steps=L_steps, closing=L_closing)


# ---------------------------------------------------------------- renderers
def rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def paras_of(el):
    out = []
    for p in el["paras"]:
        if isinstance(p, (list, tuple)):
            out.append((p[0], p[1]))
        else:
            out.append((p, {}))
    return out

def render_pptx(deck, theme, scenes, out_path, base):
    from pptx import Presentation
    from pptx.util import Inches, Pt, Emu
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from PIL import Image

    prs = Presentation(); prs.slide_width = Inches(W); prs.slide_height = Inches(H)
    blank = prs.slide_layouts[6]
    font = theme["font"]; mono = theme.get("mono", "Consolas")
    for sc, notes in scenes:
        slide = prs.slides.add_slide(blank)
        for el in sc:
            if el["t"] == "rect":
                shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if el["radius"] else MSO_SHAPE.RECTANGLE,
                                             Inches(el["x"]), Inches(el["y"]), Inches(el["w"]), Inches(el["h"]))
                if el["radius"]:
                    shp.adjustments[0] = min(0.5, el["radius"] / min(el["w"], el["h"]))
                if el["fill"]:
                    shp.fill.solid(); shp.fill.fore_color.rgb = RGBColor(*rgb(el["fill"]))
                else:
                    shp.fill.background()
                if el["line"]:
                    shp.line.color.rgb = RGBColor(*rgb(el["line"])); shp.line.width = Pt(el["lw"] * 72)
                else:
                    shp.line.fill.background()
                shp.shadow.inherit = False
            elif el["t"] == "text":
                tb = slide.shapes.add_textbox(Inches(el["x"]), Inches(el["y"]), Inches(el["w"]), Inches(el["h"]))
                tf = tb.text_frame; tf.word_wrap = True
                tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[el["anchor"]]
                first = True
                for txt, ov in paras_of(el):
                    p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
                    p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[el["align"]]
                    p.line_spacing = el["spacing"]
                    p.space_after = Pt(ov.get("space_after", 0) * 72)
                    r = p.add_run(); r.text = txt.upper() if el["caps"] else txt
                    f = r.font; f.name = mono if el["mono"] else (el["font"] or font)
                    f.size = Pt(ov.get("size", el["size"])); f.bold = ov.get("bold", el["bold"])
                    f.color.rgb = RGBColor(*rgb(ov.get("color", el["color"])))
            elif el["t"] == "poly":
                pts = [(Inches(x), Inches(y)) for x, y in el["pts"]]
                fb = slide.shapes.build_freeform(pts[0][0], pts[0][1], scale=1.0)
                fb.add_line_segments(pts[1:], close=True)
                shp = fb.convert_to_shape()
                shp.fill.solid(); shp.fill.fore_color.rgb = RGBColor(*rgb(el["fill"])); shp.line.fill.background()
            elif el["t"] == "pic":
                p = Path(base) / el["path"]
                im = Image.open(p); iw, ih = im.size
                if el["fit"] == "contain":
                    sc_ = min(el["w"] / iw, el["h"] / ih); dw, dh = iw * sc_, ih * sc_
                    x = el["x"] + (el["w"] - dw) / 2; y = el["y"] + (0 if el["top"] else (el["h"] - dh) / 2)
                    if el["frame"]:
                        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(el["x"]), Inches(el["y"]), Inches(el["w"]), Inches(el["h"]))
                        bg.fill.solid(); bg.fill.fore_color.rgb = RGBColor(*rgb(el["frame"])); bg.line.fill.background()
                    slide.shapes.add_picture(str(p), Inches(x), Inches(y), Inches(dw), Inches(dh))
        if notes:
            slide.notes_slide.notes_text_frame.text = notes
    prs.save(out_path)

def render_html(deck, theme, scenes, out_path, base):
    font = theme["font"]; mono = theme.get("mono", "Consolas")
    pages = []
    for sc, _ in scenes:
        els = []
        for el in sc:
            st = f"left:{el['x']}in;top:{el['y']}in;width:{el['w']}in;height:{el['h']}in;" if el["t"] != "poly" else ""
            if el["t"] == "rect":
                bg = f"background:{el['fill']};" if el["fill"] else ""
                bd = f"border:{el['lw']}in solid {el['line']};box-sizing:border-box;" if el["line"] else ""
                rd = f"border-radius:{el['radius']}in;" if el["radius"] else ""
                els.append(f'<div class="e" style="{st}{bg}{bd}{rd}"></div>')
            elif el["t"] == "text":
                al = {"l": "flex-start", "c": "center", "r": "flex-end"}[el["align"]]
                an = {"t": "flex-start", "m": "center", "b": "flex-end"}[el["anchor"]]
                ta = {"l": "left", "c": "center", "r": "right"}[el["align"]]
                body = ""
                for txt, ov in paras_of(el):
                    t = html.escape(txt.upper() if el["caps"] else txt)
                    sz = ov.get("size", el["size"]); col = ov.get("color", el["color"]); bd = ov.get("bold", el["bold"])
                    body += (f'<p style="font-size:{sz}pt;color:{col};font-weight:{700 if bd else 400};line-height:{el["spacing"]};'
                             f'margin:0 0 {ov.get("space_after", 0)}in 0;text-align:{ta}">{t}</p>')
                ff = f"'{mono}',monospace" if el["mono"] else f"'{el['font'] or font}','Segoe UI',Arial,sans-serif"
                els.append(f'<div class="e t" style="{st}justify-content:{an};font-family:{ff};">{body}</div>')
            elif el["t"] == "poly":
                xs = [a for a, _ in el["pts"]]; ys = [b for _, b in el["pts"]]
                x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
                pts = " ".join(f"{(a - x0):.4f},{(b - y0):.4f}" for a, b in el["pts"])
                els.append(f'<svg class="e" style="left:{x0}in;top:{y0}in;width:{x1 - x0}in;height:{y1 - y0}in" '
                           f'viewBox="0 0 {x1 - x0:.4f} {y1 - y0:.4f}" preserveAspectRatio="none"><polygon points="{pts}" fill="{el["fill"]}"/></svg>')
            elif el["t"] == "pic":
                p = Path(base) / el["path"]
                mime = mimetypes.guess_type(str(p))[0] or "image/png"
                data = base64.b64encode(p.read_bytes()).decode()
                pos = "top" if el["top"] else "center"
                fr = f"background:{el['frame']};" if el["frame"] else ""
                els.append(f'<div class="e" style="{st}{fr}background-image:url(data:{mime};base64,{data});background-repeat:no-repeat;'
                           f'background-size:contain;background-position:center {pos};"></div>')
        pages.append('<section class="s">' + "".join(els) + "</section>")
    doc = (f'<!doctype html><meta charset="utf-8"><title>{html.escape(deck["title"])}</title><style>'
           f'@page{{size:{W}in {H}in;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;background:#000}}'
           f'.s{{position:relative;width:{W}in;height:{H}in;overflow:hidden;page-break-after:always;break-after:page}}'
           f'.e{{position:absolute}}.t{{display:flex;flex-direction:column;overflow:hidden}}'
           f'body{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}</style>' + "".join(pages))
    Path(out_path).write_text(doc, encoding="utf-8")

def find_chrome(arg):
    cands = [arg] if arg else []
    cands += [r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              "/usr/bin/google-chrome", "/usr/bin/chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    for c in cands:
        if c and os.path.exists(c):
            return c
    return None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("deck"); ap.add_argument("--out", default="out"); ap.add_argument("--chrome")
    a = ap.parse_args()
    deck_path = Path(a.deck).resolve(); base = deck_path.parent
    deck = json.loads(deck_path.read_text(encoding="utf-8"))
    theme_path = base / deck.get("theme", "theme.json")
    theme = json.loads(theme_path.read_text(encoding="utf-8"))
    slides = deck["slides"]; total = len(slides)
    scenes = []
    for i, s in enumerate(slides, 1):
        scenes.append((LAYOUTS[s["layout"]](s, theme, i, total), s.get("notes", "")))
    out = Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    stem = deck.get("file", "deck")
    render_pptx(deck, theme, scenes, out / f"{stem}.pptx", base)
    render_html(deck, theme, scenes, out / f"{stem}.html", base)
    chrome = find_chrome(a.chrome)
    if chrome:
        pdf = out / f"{stem}.pdf"
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}",
                        (out / f"{stem}.html").as_uri()], check=False, timeout=180, capture_output=True)
        print("pdf", pdf.exists(), pdf)
    else:
        print("no Chrome or Edge found: open the .html and print to PDF (Background graphics on)")
    print("pptx", out / f"{stem}.pptx", "slides", total)

if __name__ == "__main__":
    main()
