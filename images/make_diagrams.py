#!/usr/bin/env python3
"""
Cut diagrams for the mitsukude sled. Plain Python, no dependencies.

    python3 make_diagrams.py

Outputs lattice.svg, piece-a.svg, piece-b.svg next to this file.
Edit CONFIG, re-run, commit the SVGs.

GEOMETRY (confirmed, this is what the sled actually does):

  Piece A  -- the straight strips.
             Two cuts, ONE ON EACH FACE, each 1/3 of the thickness deep.
             The middle third runs continuous through the joint.

  Piece B  -- the diagonals.
             Two cuts, BOTH ON THE SAME FACE, at the two different fence angles.
             One goes 2/3 deep, the other 1/3 deep.

Three members, thirds of the thickness. That's the "three" in 三つ組手.
"""

import math

CONFIG = {
    # --- confirmed ---------------------------------------------------------
    "lattice_angle_deg": 60.0,   # triangular lattice. exact.
    "piece_a_depth":     "T/3",  # both faces
    "piece_b_depth_1":   "2T/3", # fence 1
    "piece_b_depth_2":   "T/3",  # fence 2, same face

    # --- MEASURE OFF YOUR OWN CUT PIECES -----------------------------------
    "stock_thickness_mm": None,  # T
    "stock_width_mm":     None,  # W -- mill to match your saw kerf (1/8" = 3.175 on a standard blade)
    "notch_pitch_mm":     None,  # node to node
    "fence_angle_deg":    None,  # cut angle off square
    "blade_kerf_mm":      None,  # measured, not off the box. slot width = one pass = kerf.
}

INK, MUTED, FILL = "#1c1c1c", "#8a8a8a", "#f2ede4"
RAIL, DIAG, CUT = "#2f6f8f", "#b5651d", "#c0392b"
F1, F2 = "#2f6f8f", "#7a4fa3"          # fence 1 / fence 2
FONT = 'font-family="Inter, Helvetica, Arial, sans-serif"'


def unset():
    return any(CONFIG[k] is None for k in
               ("stock_thickness_mm", "stock_width_mm", "notch_pitch_mm", "fence_angle_deg"))


def dim(key, unit="mm", sym="?"):
    v = CONFIG.get(key)
    return f"{v:g} {unit}" if v is not None else sym


def head(w, h, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{t}">\n<title>{t}</title>\n'
            f'<rect width="{w}" height="{h}" fill="#fff"/>\n')


def mark(w, h):
    if not unset():
        return ""
    return (f'<text x="{w/2}" y="{h/2}" {FONT} font-size="{min(w,h)*0.15:.0f}" fill="{CUT}" '
            f'fill-opacity="0.08" font-weight="700" text-anchor="middle" '
            f'dominant-baseline="middle" transform="rotate(-24 {w/2} {h/2})">'
            f'DIMENSIONS TBD</text>\n')


def txt(x, y, s, size=13, fill=INK, anchor="start", weight="400"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" {FONT} font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{s}</text>\n')


def hdim(x1, x2, y, s):
    o = (f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="{MUTED}" stroke-width="1"/>\n')
    for x in (x1, x2):
        o += f'<line x1="{x:.1f}" y1="{y-4:.1f}" x2="{x:.1f}" y2="{y+4:.1f}" stroke="{MUTED}" stroke-width="1"/>\n'
    mx = (x1 + x2) / 2
    o += f'<rect x="{mx-30:.1f}" y="{y-9:.1f}" width="60" height="15" fill="#fff"/>\n'
    o += txt(mx, y + 3, s, 12, MUTED, "middle")
    return o


# --------------------------------------------------------------------------
def lattice():
    W, H = 720, 520
    bx, by, bw, bh = 40, 86, 500, 380
    pitch = 72.0
    hh = pitch * math.sin(math.radians(60))

    s = head(W, H, "Mitsukude lattice")
    s += txt(40, 38, "Mitsukude — the triangular base grid", 19, weight="600")
    s += txt(40, 62, "Three strip directions at 60°. Straight strips one way, diagonals the other two.",
             12.5, MUTED)
    s += f'<clipPath id="w"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}"/></clipPath>\n'
    s += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{FILL}"/>\n<g clip-path="url(#w)">\n'

    cx, cy, L = bx + bw / 2, by + bh / 2, 800
    for ang, col, wd in ((0.0, RAIL, 5.5), (60.0, DIAG, 4.0), (120.0, DIAG, 4.0)):
        a = math.radians(ang)
        dx, dy, nx, ny = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
        for k in range(-8, 9):
            ox, oy = cx + nx * k * hh, cy + ny * k * hh
            s += (f'<line x1="{ox-dx*L:.1f}" y1="{oy-dy*L:.1f}" x2="{ox+dx*L:.1f}" '
                  f'y2="{oy+dy*L:.1f}" stroke="{col}" stroke-width="{wd}" '
                  f'stroke-linecap="round" opacity="0.9"/>\n')
    s += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="16" fill="none" stroke="{CUT}" stroke-width="2.5"/>\n'
    s += '</g>\n'
    s += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="none" stroke="{INK}" stroke-width="1"/>\n'
    s += (f'<path d="M {cx+56:.1f} {cy:.1f} A 56 56 0 0 0 {cx+56*math.cos(math.radians(60)):.1f} '
          f'{cy-56*math.sin(math.radians(60)):.1f}" fill="none" stroke="{CUT}" stroke-width="2" '
          f'stroke-dasharray="4 3"/>\n')
    s += txt(cx + 68, cy - 28, "60°", 14, CUT, weight="600")

    lx, ly = bx + bw + 26, by + 16
    s += txt(lx, ly, "Legend", 13, weight="600")
    s += f'<line x1="{lx}" y1="{ly+24}" x2="{lx+30}" y2="{ly+24}" stroke="{RAIL}" stroke-width="5.5" stroke-linecap="round"/>\n'
    s += txt(lx + 38, ly + 28, "Piece A", 12.5, weight="600")
    s += txt(lx, ly + 46, "straight strips", 11, MUTED)
    s += txt(lx, ly + 62, "cut T/3 on both faces", 11, MUTED)
    s += f'<line x1="{lx}" y1="{ly+92}" x2="{lx+30}" y2="{ly+92}" stroke="{DIAG}" stroke-width="4" stroke-linecap="round"/>\n'
    s += txt(lx + 38, ly + 96, "Piece B", 12.5, weight="600")
    s += txt(lx, ly + 114, "diagonals, 2 directions", 11, MUTED)
    s += txt(lx, ly + 130, "2T/3 + T/3, same face", 11, MUTED)
    s += txt(lx, ly + 170, "Pitch", 12.5, weight="600")
    s += txt(lx, ly + 188, dim("notch_pitch_mm", sym="TBD"), 11, MUTED)
    s += txt(lx, ly + 214, "Stock", 12.5, weight="600")
    s += txt(lx, ly + 232, dim("stock_width_mm", sym="W") + " × " + dim("stock_thickness_mm", sym="T"), 11, MUTED)
    s += mark(W, H)
    return s + "</svg>\n"


# --------------------------------------------------------------------------
def piece_a():
    W, H = 880, 500
    s = head(W, H, "Piece A - straight strip")
    s += txt(40, 38, "Piece A — straight strip", 19, weight="600")
    s += txt(40, 62, "Two cuts per node, ONE ON EACH FACE, each T/3 deep. "
                     "The middle third runs through unbroken.", 12.5, MUTED)

    x0, y0, sw, sh = 150, 108, 560, 72
    s += txt(x0, y0 - 12, "PLAN VIEW", 11, MUTED, weight="600")
    s += f'<rect x="{x0}" y="{y0}" width="{sw}" height="{sh}" fill="{FILL}" stroke="{INK}" stroke-width="1.5"/>\n'

    ang = CONFIG["fence_angle_deg"] or 30.0
    run = sh * math.tan(math.radians(ang))
    half, n = 11.0, 4
    step = sw / (n + 1)
    xs = [x0 + (i + 1) * step for i in range(n)]
    for cx in xs:
        for sgn, col, dash in ((1, F1, ""), (-1, F2, 'stroke-dasharray="5 3"')):
            r = run * sgn
            pts = [(cx - half + r / 2, y0), (cx + half + r / 2, y0),
                   (cx + half - r / 2, y0 + sh), (cx - half - r / 2, y0 + sh)]
            d = " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts)
            s += f'<polygon points="{d}" fill="{col}" fill-opacity="0.20" stroke="{col}" stroke-width="1.4" {dash}/>\n'

    s += hdim(xs[0], xs[1], y0 + sh + 32, dim("notch_pitch_mm", sym="pitch"))
    s += txt(x0 - 14, y0 + sh / 2 + 4, dim("stock_width_mm", sym="W"), 12, MUTED, "end")

    ly = y0 + sh + 62
    s += f'<rect x="{x0}" y="{ly}" width="14" height="10" fill="{F1}" fill-opacity="0.2" stroke="{F1}"/>\n'
    s += txt(x0 + 22, ly + 9, "fence 1 — cut on TOP face, T/3 deep", 11.5, INK)
    s += f'<rect x="{x0+300}" y="{ly}" width="14" height="10" fill="{F2}" fill-opacity="0.2" stroke="{F2}" stroke-dasharray="4 2"/>\n'
    s += txt(x0 + 322, ly + 9, "fence 2 — flip, cut on BOTTOM face, T/3 deep", 11.5, INK)

    # section
    y1, th = 330, 78
    s += txt(x0, y1 - 12, "SECTION — through a node", 11, MUTED, weight="600")
    s += f'<rect x="{x0}" y="{y1}" width="{sw}" height="{th}" fill="{FILL}" stroke="{INK}" stroke-width="1.5"/>\n'
    t3 = th / 3
    for yy in (y1 + t3, y1 + 2 * t3):
        s += f'<line x1="{x0}" y1="{yy:.1f}" x2="{x0+sw}" y2="{yy:.1f}" stroke="{MUTED}" stroke-width="0.8" stroke-dasharray="6 4"/>\n'
    for cx in xs:
        s += (f'<rect x="{cx-half-6:.1f}" y="{y1}" width="{2*half+12:.1f}" height="{t3:.1f}" '
              f'fill="#fff" stroke="{F1}" stroke-width="1.5"/>\n')
        s += (f'<rect x="{cx-half-6:.1f}" y="{y1+2*t3:.1f}" width="{2*half+12:.1f}" height="{t3:.1f}" '
              f'fill="#fff" stroke="{F2}" stroke-width="1.5" stroke-dasharray="5 3"/>\n')
    s += txt(x0 - 14, y1 + th / 2 + 4, dim("stock_thickness_mm", sym="T"), 12, MUTED, "end")
    s += txt(x0 + sw + 14, y1 + t3 / 2 + 4, "T/3", 12.5, F1, weight="600")
    s += txt(x0 + sw + 14, y1 + th / 2 + 4, "T/3 web", 12.5, INK, weight="600")
    s += txt(x0 + sw + 14, y1 + 2.5 * t3 + 4, "T/3", 12.5, F2, weight="600")

    s += txt(40, H - 44, "Blade height for both cuts = T/3. Do not move it between the two passes — "
                         "flip the strip instead.", 11.5, INK)
    s += txt(40, H - 24, "Cut angles are template values until fence_angle_deg is set in CONFIG. "
                         "Depths are confirmed.", 11, CUT)
    s += mark(W, H)
    return s + "</svg>\n"


# --------------------------------------------------------------------------
def piece_b():
    W, H = 880, 500
    s = head(W, H, "Piece B - diagonal")
    s += txt(40, 38, "Piece B — diagonal", 19, weight="600")
    s += txt(40, 62, "Two cuts per node, BOTH ON THE SAME FACE. Fence 1 goes 2T/3 deep, "
                     "fence 2 goes T/3 deep.", 12.5, MUTED)

    x0, y0, sw, sh = 150, 108, 560, 72
    s += txt(x0, y0 - 12, "PLAN VIEW", 11, MUTED, weight="600")
    s += f'<rect x="{x0}" y="{y0}" width="{sw}" height="{sh}" fill="{FILL}" stroke="{INK}" stroke-width="1.5"/>\n'

    ang = CONFIG["fence_angle_deg"] or 30.0
    run = sh * math.tan(math.radians(ang))
    half, n = 11.0, 4
    step = sw / (n + 1)
    xs = [x0 + (i + 1) * step for i in range(n)]
    # The two cuts ADJOIN — they share a wall and form one continuous opening.
    for cx in xs:
        for off, sgn, col, dash in ((-half, 1, F1, ""), (half, -1, F2, 'stroke-dasharray="5 3"')):
            r = run * sgn
            c = cx + off
            pts = [(c - half + r / 2, y0), (c + half + r / 2, y0),
                   (c + half - r / 2, y0 + sh), (c - half - r / 2, y0 + sh)]
            d = " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts)
            s += f'<polygon points="{d}" fill="{col}" fill-opacity="0.20" stroke="{col}" stroke-width="1.4" {dash}/>\n'

    s += hdim(xs[0], xs[1], y0 + sh + 32, dim("notch_pitch_mm", sym="pitch"))
    s += txt(x0 - 14, y0 + sh / 2 + 4, dim("stock_width_mm", sym="W"), 12, MUTED, "end")

    ly = y0 + sh + 62
    s += f'<rect x="{x0}" y="{ly}" width="14" height="10" fill="{F1}" fill-opacity="0.2" stroke="{F1}"/>\n'
    s += txt(x0 + 22, ly + 9, "fence 1 — 2T/3 deep", 11.5, INK)
    s += f'<rect x="{x0+240}" y="{ly}" width="14" height="10" fill="{F2}" fill-opacity="0.2" stroke="{F2}" stroke-dasharray="4 2"/>\n'
    s += txt(x0 + 262, ly + 9, "fence 2 — T/3 deep, SAME face, no flip", 11.5, INK)

    y1, th = 330, 78
    s += txt(x0, y1 - 12, "SECTION — through a node", 11, MUTED, weight="600")
    s += f'<rect x="{x0}" y="{y1}" width="{sw}" height="{th}" fill="{FILL}" stroke="{INK}" stroke-width="1.5"/>\n'
    t3 = th / 3
    for yy in (y1 + t3, y1 + 2 * t3):
        s += f'<line x1="{x0}" y1="{yy:.1f}" x2="{x0+sw}" y2="{yy:.1f}" stroke="{MUTED}" stroke-width="0.8" stroke-dasharray="6 4"/>\n'
    w = half + 9
    for cx in xs:
        # one opening, stepped floor: deep half then shallow half, sharing a wall
        s += (f'<rect x="{cx-w:.1f}" y="{y1}" width="{w:.1f}" height="{2*t3:.1f}" '
              f'fill="#fff" stroke="{F1}" stroke-width="1.5"/>\n')
        s += (f'<rect x="{cx:.1f}" y="{y1}" width="{w:.1f}" height="{t3:.1f}" '
              f'fill="#fff" stroke="{F2}" stroke-width="1.5" stroke-dasharray="5 3"/>\n')
        s += (f'<line x1="{cx:.1f}" y1="{y1:.1f}" x2="{cx:.1f}" y2="{y1+t3:.1f}" '
              f'stroke="#fff" stroke-width="2.5"/>\n')
    s += txt(x0 - 14, y1 + th / 2 + 4, dim("stock_thickness_mm", sym="T"), 12, MUTED, "end")
    s += txt(x0 + sw + 14, y1 + 16, "T/3", 12.5, F2, weight="600")
    s += txt(x0 + sw + 14, y1 + 48, "2T/3", 12.5, F1, weight="600")

    s += txt(40, H - 62, "The two cuts ADJOIN — they share a wall and form one opening with a "
                         "stepped floor, not two separate pockets.", 11.5, INK)
    s += txt(40, H - 42, "Both from the same face — the strip never gets flipped. "
                         "Blade height changes between them.", 11.5, INK)
    s += txt(40, H - 22, "Which side is deep depends on cut order and fence. Cut angles are "
                         "template values until fence_angle_deg is set.", 11, CUT)
    s += mark(W, H)
    return s + "</svg>\n"


if __name__ == "__main__":
    for name, fn in (("lattice.svg", lattice), ("piece-a.svg", piece_a), ("piece-b.svg", piece_b)):
        open(name, "w", encoding="utf-8").write(fn())
        print("wrote", name)
    if unset():
        print("\nCONFIG dimensions still unset — drawings are stamped DIMENSIONS TBD.")
