"""3D-style cartoon art drawn with code (nothing to download, free): a talking robot mascot and topic icons."""
import math
from PIL import Image, ImageDraw, ImageFilter

SS = 2  # draw at 2x size, then shrink: smooth edges
ICONS = ("server", "firewall", "router", "network", "iot", "cpu", "cloud", "shield", "globe", "planet", "bulb")
ICON_BOX = (340, 260)     # design size of every icon
MASCOT_BOX = (240, 270)   # design size of the mascot


def _mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def _light(c, f):
    return _mix(c, (255, 255, 255), f)


def _dark(c, f):
    return _mix(c, (0, 0, 0), f)


class Pen:
    """Draws in design units; k scales everything to the real canvas."""

    def __init__(self, img, k):
        self.img, self.d, self.k = img, ImageDraw.Draw(img), k

    def shadow(self, cx, cy, w, h):
        k = self.k
        layer = Image.new("RGBA", self.img.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).ellipse([(cx - w / 2) * k, (cy - h / 2) * k, (cx + w / 2) * k, (cy + h / 2) * k],
                                      fill=(0, 0, 0, 120))
        layer = layer.filter(ImageFilter.GaussianBlur(5 * k))
        self.img.alpha_composite(layer)
        self.d = ImageDraw.Draw(self.img)

    def sphere(self, cx, cy, r, color):
        k = self.k
        steps = 22
        for i in range(steps):
            t = i / (steps - 1)
            rr = r * (1 - t * 0.85)
            ox, oy = -r * 0.28 * t, -r * 0.32 * t
            col = _mix(_dark(color, 0.38), _light(color, 0.7), t ** 1.1)
            self.d.ellipse([(cx + ox - rr) * k, (cy + oy - rr) * k, (cx + ox + rr) * k, (cy + oy + rr) * k], fill=col)

    def box(self, x, y, w, h, depth, color):
        """A 3D block: front face, lit top, shaded right side."""
        k, dy = self.k, depth * 0.6
        P = lambda pts: [(px * k, py * k) for px, py in pts]
        self.d.polygon(P([(x, y), (x + depth, y - dy), (x + w + depth, y - dy), (x + w, y)]), fill=_light(color, 0.35))
        self.d.polygon(P([(x + w, y), (x + w + depth, y - dy), (x + w + depth, y + h - dy), (x + w, y + h)]), fill=_dark(color, 0.38))
        self.d.rounded_rectangle([x * k, y * k, (x + w) * k, (y + h) * k], radius=max(2, h * 0.1) * k, fill=color)
        self.d.line([(x * k, y * k), ((x + w) * k, y * k)], fill=_light(color, 0.6), width=int(2 * k))

    def rrect(self, x0, y0, x1, y1, r, fill, outline=None, width=0):
        k = self.k
        self.d.rounded_rectangle([x0 * k, y0 * k, x1 * k, y1 * k], radius=r * k, fill=fill,
                                 outline=outline, width=int(width * k))

    def ell(self, x0, y0, x1, y1, fill=None, outline=None, width=0):
        k = self.k
        self.d.ellipse([x0 * k, y0 * k, x1 * k, y1 * k], fill=fill, outline=outline, width=int(width * k))

    def poly(self, pts, fill):
        self.d.polygon([(x * self.k, y * self.k) for x, y in pts], fill=fill)

    def line(self, pts, fill, width):
        self.d.line([(x * self.k, y * self.k) for x, y in pts], fill=fill, width=int(width * self.k))

    def arc(self, x0, y0, x1, y1, a0, a1, fill, width):
        k = self.k
        self.d.arc([x0 * k, y0 * k, x1 * k, y1 * k], a0, a1, fill=fill, width=int(width * k))


# ------------------------------------------------------------------ topic icons (design box 340 x 260)

def _wifi(p, cx, cy, acc, a0, a1, radii=(22, 40, 58)):
    for r in radii:
        p.arc(cx - r, cy - r, cx + r, cy + r, a0, a1, acc, 8)
    p.sphere(cx, cy, 7, acc)


def _server(p, acc):
    body = (88, 106, 146)
    for i, y in enumerate((186, 134, 82)):
        p.box(70, y, 180, 50, 38, body)
        p.rrect(160, y + 20, 235, y + 30, 4, _dark(body, 0.5))
        p.sphere(94, y + 25, 8, (90, 230, 120))
        p.sphere(120, y + 25, 8, acc if i % 2 else (255, 190, 60))


def _router(p, acc):
    body = (74, 84, 120)
    p.box(60, 160, 200, 46, 40, body)
    for x in (88, 214):
        p.rrect(x - 5, 70, x + 5, 150, 4, _dark(body, 0.3))
        p.sphere(x, 66, 9, acc)
    _wifi(p, 160, 130, acc, 225, 315)
    for i, c in enumerate(((90, 230, 120), (255, 190, 60), acc)):
        p.sphere(88 + i * 26, 183, 7, c)


def _firewall(p, acc):
    colors = ((205, 78, 52), (188, 64, 44), (222, 96, 60))
    n = 0
    for row in range(4):
        y = 205 - row * 36
        if row % 2 == 0:
            cells = [(50, 78), (132, 78), (214, 78)]
        else:
            cells = [(50, 38), (92, 78), (174, 78), (256, 38)]
        for x, w in cells:
            p.box(x, y, w, 32, 18, colors[n % 3])
            n += 1
    p.poly([(170, 6), (200, 48), (191, 68), (212, 92), (128, 92), (149, 68), (140, 48)], (255, 140, 30))
    p.poly([(170, 36), (188, 66), (181, 82), (194, 92), (146, 92), (159, 82), (152, 66)], (255, 214, 70))


def _network(p, acc):
    nodes = [(170, 125, 36, (80, 150, 255)), (70, 62, 25, (255, 170, 60)), (270, 62, 25, (120, 220, 140)),
             (80, 195, 25, (255, 120, 170)), (265, 195, 25, (180, 140, 255))]
    for x, y, r, c in nodes[1:]:
        p.line([(170, 125), (x, y)], (190, 205, 235), 8)
    for x, y, r, c in nodes:
        p.sphere(x, y, r, c)


def _iot(p, acc):
    p.box(48, 184, 52, 46, 16, (40, 170, 170))
    p.sphere(74, 207, 6, (90, 230, 120))
    p.box(140, 160, 60, 28, 14, (120, 128, 150))
    p.rrect(146, 150, 194, 164, 5, (96, 104, 128))
    p.sphere(170, 100, 56, (255, 214, 70))
    _wifi(p, 252, 112, acc, -50, 50)


def _cpu(p, acc):
    for i in range(6):
        x = 108 + i * 24
        p.rrect(x, 208, x + 10, 226, 2, (200, 205, 220))
    for i in range(5):
        y = 112 + i * 22
        p.rrect(72, y, 90, y + 10, 2, (200, 205, 220))
    p.box(90, 96, 160, 112, 34, (52, 60, 92))
    p.rrect(126, 120, 214, 184, 8, (28, 32, 50), outline=acc, width=3)
    p.rrect(152, 140, 188, 164, 5, acc)


def _cloud(p, acc):
    c = (222, 236, 255)
    for x, y, r in ((112, 142, 50), (172, 108, 62), (236, 142, 50), (150, 168, 40), (206, 168, 40)):
        p.sphere(x, y, r, c)
    p.poly([(172, 66), (206, 112), (186, 112), (186, 160), (158, 160), (158, 112), (138, 112)], acc)


def _shield(p, acc):
    p.poly([(170, 20), (70, 55), (78, 150), (170, 240)], (80, 150, 255))
    p.poly([(170, 20), (270, 55), (262, 150), (170, 240)], (42, 98, 205))
    p.arc(143, 78, 197, 134, 180, 360, (235, 240, 255), 10)
    p.box(138, 112, 64, 54, 12, acc)
    p.sphere(170, 138, 7, (30, 34, 50))


def _globe(p, acc):
    p.sphere(170, 125, 96, (50, 130, 230))
    for w in (40, 78):
        p.ell(170 - w, 30, 170 + w, 220, outline=(190, 225, 255), width=3)
    p.ell(74, 108, 266, 142, outline=(190, 225, 255), width=3)
    p.poly([(128, 72), (162, 60), (186, 90), (160, 116), (134, 102)], (90, 200, 110))
    p.poly([(190, 150), (226, 140), (236, 176), (206, 196), (186, 176)], (90, 200, 110))


def _planet(p, acc):
    p.sphere(160, 128, 80, (255, 140, 90))
    p.ell(48, 110, 272, 156, outline=(255, 232, 170), width=9)
    p.sphere(272, 56, 22, (190, 200, 230))


def _bulb(p, acc):
    for a in range(-60, 61, 30):
        x, y = 170 + 76 * math.sin(math.radians(a)), 118 - 76 * math.cos(math.radians(a))
        x2, y2 = 170 + 98 * math.sin(math.radians(a)), 118 - 98 * math.cos(math.radians(a))
        p.line([(x, y), (x2, y2)], acc, 7)
    p.box(140, 178, 60, 30, 14, (120, 128, 150))
    p.rrect(146, 164, 194, 182, 6, (96, 104, 128))
    p.sphere(170, 118, 56, (255, 214, 70))


_DRAW = {"server": _server, "router": _router, "firewall": _firewall, "network": _network, "iot": _iot,
         "cpu": _cpu, "cloud": _cloud, "shield": _shield, "globe": _globe, "planet": _planet, "bulb": _bulb}


def icon_sprite(name, accent, width):
    """RGBA picture of a 3D-style icon, `width` pixels wide."""
    k = SS
    img = Image.new("RGBA", (ICON_BOX[0] * k, ICON_BOX[1] * k), (0, 0, 0, 0))
    p = Pen(img, k)
    p.shadow(170, 238, 230, 26)
    _DRAW.get(name, _bulb)(p, accent)
    h = int(width * ICON_BOX[1] / ICON_BOX[0])
    return img.resize((width, h), Image.LANCZOS)


# ------------------------------------------------------------------ the talking robot mascot (design box 240 x 270)

def mascot_sprite(accent, mouth, blink, height):
    """mouth: None = closed smile, or 0..1 = how wide it is open. blink: True = eyes closed."""
    k = SS
    img = Image.new("RGBA", (MASCOT_BOX[0] * k, MASCOT_BOX[1] * k), (0, 0, 0, 0))
    p = Pen(img, k)
    blue, dark = (72, 124, 232), (46, 80, 170)
    p.shadow(120, 260, 150, 18)
    p.sphere(95, 250, 17, dark)
    p.sphere(145, 250, 17, dark)
    p.sphere(62, 200, 17, blue)
    p.sphere(178, 200, 17, blue)
    p.sphere(120, 200, 52, blue)
    p.rrect(98, 188, 142, 222, 8, (20, 26, 52))
    p.sphere(110, 205, 5, accent)
    p.sphere(130, 205, 5, (90, 230, 120))
    p.sphere(42, 108, 16, dark)
    p.sphere(198, 108, 16, dark)
    p.line([(120, 40), (120, 20)], (40, 60, 120), 6)
    p.sphere(120, 14, 11, accent)
    p.sphere(120, 105, 78, (112, 172, 255))
    p.rrect(64, 66, 176, 142, 34, (14, 18, 38))
    p.line([(86, 72), (154, 72)], (60, 80, 130), 3)
    for ex in (96, 144):
        if blink:
            p.arc(ex - 15, 92, ex + 15, 114, 200, 340, accent, 5)
        else:
            p.sphere(ex, 100, 15, accent)
            p.ell(ex - 8, 91, ex - 1, 98, fill=(255, 255, 255))
    p.ell(70, 118, 86, 128, fill=(255, 120, 160))
    p.ell(154, 118, 170, 128, fill=(255, 120, 160))
    if mouth is None:
        p.arc(104, 108, 136, 134, 20, 160, accent, 5)
    else:
        h = 6 + 20 * mouth
        p.ell(108, 118, 132, 118 + h, fill=(255, 110, 130))
    w = int(height * MASCOT_BOX[0] / MASCOT_BOX[1])
    return img.resize((w, height), Image.LANCZOS)
