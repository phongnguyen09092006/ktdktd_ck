"""Small, dependency-free SVG drawing primitives for the ME2009 diagrams."""

import math
import re
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import Literal
from xml.etree import ElementTree as ET

INK = "#0F172A"
NAVY = "#1E3A5F"
PAPER = "#F8FAFC"
WHITE = "#FFFFFF"
SLATE = "#64748B"
BLUE = "#2563EB"
SANS = "'Segoe UI', Arial, sans-serif"
MONO = "'Consolas', monospace"
Point = tuple[float, float]
Anchor = Literal["start", "middle", "end"]
_SCRIPT = re.compile(r"([_^])\{([^{}]+)\}")


class Drawing:
    """A standalone SVG. All coordinates are in viewBox units."""

    def __init__(self, width: int, height: int, title: str) -> None:
        if not 640 <= width <= 780 or height <= 40 or not title.strip():
            raise ValueError("Invalid illustration dimensions or title")
        self.width = width
        self.height = height
        self.root = ET.Element(
            "svg",
            xmlns="http://www.w3.org/2000/svg",
            width=str(width),
            height=str(height),
            viewBox=f"0 0 {width} {height}",
            role="img",
        )
        ET.SubElement(self.root, "title").text = title
        ET.SubElement(self.root, "rect", width="100%", height="100%", fill=WHITE)
        self.defs = ET.Element("defs")
        self._arrows: dict[str, str] = {}

    def _arrow(self, color: str) -> str:
        if color not in self._arrows:
            if not self._arrows:
                self.root.insert(2, self.defs)
            name = f"arrow{len(self._arrows)}"
            marker = ET.SubElement(
                self.defs,
                "marker",
                id=name,
                markerWidth="10",
                markerHeight="10",
                refX="10",
                refY="5",
                orient="auto",
                markerUnits="userSpaceOnUse",
                viewBox="0 0 10 10",
            )
            ET.SubElement(marker, "path", d="M0 0 L10 5 L0 10 Z", fill=color)
            self._arrows[color] = f"url(#{name})"
        return self._arrows[color]

    def path(
        self, d: str, *, color: str = INK, weight: float = 1.8,
        arrow: bool = False, dashed: bool = False,
    ) -> None:
        attrs = {"stroke-width": str(weight), "stroke-linejoin": "round"}
        if arrow:
            attrs["marker-end"] = self._arrow(color)
        if dashed:
            attrs["stroke-dasharray"] = "7 4"
        ET.SubElement(self.root, "path", attrs, d=d, stroke=color, fill="none")

    def line(
        self, *points: Point, color: str = INK, weight: float = 1.8,
        arrow: bool = False, dashed: bool = False,
    ) -> None:
        if len(points) < 2:
            raise ValueError("A line needs two or more points")
        d = "M" + " L".join(f"{x:g} {y:g}" for x, y in points)
        self.path(d, color=color, weight=weight, arrow=arrow, dashed=dashed)

    def wire(self, *points: Point, secondary: bool = False) -> None:
        self.line(*points, arrow=True, color=BLUE if secondary else INK, dashed=secondary)

    def rect(
        self, x: float, y: float, width: float, height: float, *, color: str = NAVY,
        fill: str = PAPER, radius: float = 0, weight: float = 1.8, dashed: bool = False,
    ) -> None:
        attrs = {"stroke-width": str(weight)}
        if dashed:
            attrs["stroke-dasharray"] = "7 4"
        ET.SubElement(
            self.root, "rect", attrs, x=f"{x:g}", y=f"{y:g}", width=f"{width:g}",
            height=f"{height:g}", rx=f"{radius:g}", fill=fill, stroke=color,
        )

    def circle(
        self, x: float, y: float, r: float, *, color: str = NAVY,
        fill: str = WHITE, weight: float = 1.8,
    ) -> None:
        ET.SubElement(
            self.root, "circle", {"stroke-width": str(weight)}, cx=f"{x:g}", cy=f"{y:g}",
            r=f"{r:g}", stroke=color, fill=fill,
        )

    def dot(self, x: float, y: float) -> None:
        self.circle(x, y, 4, fill=INK, color=INK, weight=0)

    def gridline(self, start: Point, end: Point, *, minor: bool = False) -> None:
        self.line(start, end, color=SLATE, weight=0.8 if minor else 1)
        self.root[-1].set("stroke-opacity", "0.12" if minor else "0.24")

    def shade(self, *points: Point, opacity: float = 0.12) -> None:
        if len(points) < 3 or not 0 < opacity <= 1:
            raise ValueError("A shaded region needs a polygon and a valid opacity")
        path = "M" + " L".join(f"{x:g} {y:g}" for x, y in points) + " Z"
        ET.SubElement(self.root, "path", d=path, fill=BLUE, opacity=str(opacity))

    def spring(self, left: float, right: float, y: float, *, turns: int = 7) -> None:
        """Horizontal spring with straight attachment rods at each end."""
        if turns < 1 or right <= left:
            raise ValueError("Invalid spring geometry")
        rod = (right - left) * 0.18
        pitch = (right - left - 2 * rod) / turns
        peaks = [(left + rod + (i + 0.5) * pitch / 2, y + (14 if i % 2 else -14))
                 for i in range(2 * turns)]
        self.line((left, y), (left + rod, y), *peaks, (right - rod, y), (right, y), weight=2.2)

    def dashpot(self, left: float, right: float, y: float) -> None:
        if right <= left:
            raise ValueError("Invalid dashpot geometry")
        x = (left + right) / 2
        r = (right - left) * 0.17
        self.line((left, y), (x - r, y), weight=2.2)
        self.line((x + r, y - 17), (x - r, y - 17), (x - r, y + 17), (x + r, y + 17), weight=2.2)
        self.line((x, y - 13), (x, y + 13), weight=4)
        self.line((x, y), (right, y), weight=2.2)

    def text(
        self, x: float, y: float, label: str, *, size: int = 18, color: str = INK,
        bold: bool = False, mono: bool = False, anchor: Anchor = "middle",
    ) -> None:
        """Center the cap height at y. Only explicit _{...}/^{...} denote scripts."""
        if size < 13:
            raise ValueError("Labels must be at least 13 px")
        attrs = {
            "font-family": MONO if mono else SANS,
            "font-size": str(size),
            "font-weight": "700" if bold else "400",
            "text-anchor": anchor,
        }
        node = ET.SubElement(
            self.root, "text", attrs, x=f"{x:g}", y=f"{y + 0.33 * size:g}", fill=color,
        )
        parts = _SCRIPT.split(label)
        node.text = parts[0]
        for index in range(1, len(parts), 3):
            kind, value, suffix = parts[index:index + 3]
            shift = round(size * (0.24 if kind == "_" else -0.36))
            script = {"dy": str(shift), "font-size": str(max(13, round(size * 0.74)))}
            ET.SubElement(node, "tspan", script).text = value
            if suffix or index + 3 < len(parts):
                ET.SubElement(node, "tspan", dy=str(-shift)).text = suffix

    def block(
        self, x: float, y: float, width: float, label: str, *, height: float = 44,
        size: int = 18, unknown: bool = False,
    ) -> None:
        self.rect(
            x - width / 2, y - height / 2, width, height, radius=3,
            color=BLUE if unknown else NAVY, fill=WHITE if unknown else PAPER,
            dashed=unknown,
        )
        self.text(x, y, label, size=size, bold=unknown, color=BLUE if unknown else NAVY)

    def fraction(
        self, x: float, y: float, width: float, name: str, numerator: str, denominator: str,
    ) -> None:
        """A transfer block with a stacked fraction instead of a slash expression."""
        self.rect(x - width / 2, y - 29, width, 58, radius=3)
        mid = x + (32 if "_{" in name else 28)
        self.text(x - 30, y, f"{name} =", size=17, color=NAVY)
        self.text(mid, y - 13, numerator, size=17, color=NAVY)
        self.line((mid - 24, y), (mid + 24, y), color=NAVY, weight=1.4)
        self.text(mid, y + 12, denominator, size=17, color=NAVY)

    def summer(
        self, x: float, y: float, label: str = "Σ", *, left: str = "+",
        top: str = "", bottom: str = "",
    ) -> None:
        """Summing junction with signs beside the incoming arrowheads."""
        self.circle(x, y, 18)
        self.text(x, y, label, size=17, bold=True, color=NAVY)
        for sign, dx, dy in ((left, -31, -14), (top, 14, -31), (bottom, 14, 31)):
            if sign:
                if sign not in ("+", "−"):
                    raise ValueError(f"Unexpected input sign {sign!r}")
                self.text(x + dx, y + dy, sign, bold=True, size=20)

    def signal(self, x: float, y: float, label: str, *, anchor: Anchor = "middle") -> None:
        self.text(x, y, label, size=17, color=BLUE, anchor=anchor)

    def node(self, x: float, y: float, label: str) -> None:
        self.circle(x, y, 19, fill=PAPER)
        self.text(x, y, label, color=NAVY, bold=True)

    def step(
        self, x: float, y: float, label: str, *, width: float = 82,
        initial: bool = False, action: str = "", action_width: float = 180,
    ) -> None:
        """SFC step, optionally paired with its separate action box."""
        left = x - width / 2
        self.rect(left, y - 22, width, 44)
        if initial:
            self.rect(left + 5, y - 17, width - 10, 34, weight=1.4)
        self.text(x, y, label, mono=True, bold=True, size=19, color=NAVY)
        if action:
            right = left + width
            self.line((right, y), (right + 26, y))
            self.rect(right + 26, y - 19, action_width, 38, fill=WHITE)
            self.text(right + 26 + action_width / 2, y, action, size=17, mono=action.isascii())

    def transition(self, x: float, y: float, label: str) -> None:
        self.line((x - 15, y), (x + 15, y), weight=3.4)
        self.text(x + 28, y, label, mono=True, size=17, color=NAVY, anchor="start")

    def terminal(self, x: float, y: float) -> None:
        self.circle(x, y, 4, color=INK, weight=2)

    def ground(self, x: float, y: float) -> None:
        """Earth reference, with the wire ending on the longest bar."""
        for i, half in enumerate((15, 10, 5)):
            self.line((x - half, y + i * 6), (x + half, y + i * 6), weight=2)

    def supply(self, x: float, y: float, label: str) -> None:
        self.line((x - 14, y), (x + 14, y), weight=2.4)
        self.text(x, y - 22, label, size=17, color=NAVY, bold=True)

    def resistor(self, start: Point, end: Point, *, length: float = 42, sensor: bool = False) -> None:
        """IEC rectangular resistor with straight leads, centered between its nodes."""
        x1, y1 = start
        x2, y2 = end
        x, y = (x1 + x2) / 2, (y1 + y2) / 2
        if length < 20 or abs(x2 - x1) + abs(y2 - y1) < length:
            raise ValueError("Resistor body must fit between the terminals")
        if x1 == x2:
            self.line((x, min(y1, y2)), (x, y - length / 2))
            self.rect(x - 8, y - length / 2, 16, length, fill=WHITE)
            self.line((x, y + length / 2), (x, max(y1, y2)))
        elif y1 == y2:
            self.line((min(x1, x2), y), (x - length / 2, y))
            self.rect(x - length / 2, y - 8, length, 16, fill=WHITE)
            self.line((x + length / 2, y), (max(x1, x2), y))
        else:
            raise ValueError("Resistor leads must be horizontal or vertical")
        if sensor:
            self.line((x - 24, y + 24), (x + 24, y - 24), color=BLUE, arrow=True, weight=2)

    def capacitor(self, x: float, top: float, bottom: float) -> None:
        if bottom - top < 18:
            raise ValueError("Capacitor terminals are too close")
        y = (top + bottom) / 2
        self.line((x, top), (x, y - 5))
        self.line((x, y + 5), (x, bottom))
        for v in (y - 5, y + 5):
            self.line((x - 22, v), (x + 22, v), weight=2.6)

    def opamp(self, x: float, y: float, *, positive_top: bool = False) -> None:
        """Inputs at (x, y ± 22), output at (x + 96, y)."""
        self.line((x, y - 50), (x + 96, y), (x, y + 50), (x, y - 50), color=NAVY, weight=2.2)
        self.root[-1].set("fill", PAPER)
        upper, lower = ("+", "−") if positive_top else ("−", "+")
        for off, sign in ((-22, upper), (22, lower)):
            self.text(x + 17, y + off, sign, bold=True, color=INK, size=20)

    def diode(self, x: float, y: float, *, cathode: Literal["top", "bottom"], led: bool = False) -> None:
        """Vertical diode from y−25 to y+25. The triangle points to the cathode bar."""
        sign = -1 if cathode == "top" else 1
        k, a = y + 12 * sign, y - 12 * sign
        self.line((x, y - 25), (x, y - 12))
        self.line((x, y + 12), (x, y + 25))
        self.line((x - 14, a), (x + 14, a), (x, k), (x - 14, a), color=NAVY, weight=2)
        self.root[-1].set("fill", PAPER)
        self.line((x - 16, k), (x + 16, k), weight=2.8)
        if led:
            for dy in (-5, 10):
                self.line((x + 21, y + dy), (x + 45, y + dy - 19), color=BLUE, arrow=True)

    def bjt(self, x: float, y: float, kind: Literal["NPN", "PNP"]) -> None:
        """Base at x−60. Low-side NPN emits outwards, high-side PNP points inwards."""
        self.line((x - 60, y), (x - 31, y))
        self.line((x - 31, y - 21), (x - 31, y + 21), weight=3.4)
        self.text(x - 47, y - 15, "B", size=15, bold=True, color=NAVY)
        for sign in (-1, 1):
            emitter = sign == (1 if kind == "NPN" else -1)
            inner = (x - 31, y + sign * 10)
            outer = (x, y + sign * 33)
            if emitter and kind == "PNP":
                self.line(outer, inner, arrow=True, weight=2.1)
            else:
                self.line(inner, outer, arrow=emitter, weight=2.1)
            self.line(outer, (x, y + sign * 44))
            self.text(x + 16, y + sign * 34, "E" if emitter else "C", color=NAVY, size=15, bold=True)

    def nmos(self, x: float, y: float) -> None:
        """Enhancement N-MOSFET. Gate x−66, drain y−44, source y+44, body tied to source."""
        self.line((x - 66, y), (x - 39, y))
        self.line((x - 39, y - 23), (x - 39, y + 23), weight=2.6)
        for off in (-20, 0, 20):
            self.line((x - 29, y + off - 7), (x - 29, y + off + 7), weight=3.1)
        self.line((x - 29, y - 20), (x, y - 20), (x, y - 44))
        self.line((x - 29, y + 20), (x, y + 20), (x, y + 44))
        self.line((x, y + 20), (x, y), (x - 29, y), arrow=True)
        self.dot(x, y + 20)
        for dx, dy, lab in ((-55, -16, "G"), (16, -34, "D"), (16, 34, "S")):
            self.text(x + dx, y + dy, lab, size=15, bold=True, color=NAVY)

    def coil(self, x: float, y: float) -> None:
        """Four turns between (x, y−28) and (x, y+28)."""
        parts = [f"M{x:g} {y - 28:g}"]
        for i in range(4):
            t = y - 28 + 14 * i
            parts.append(f"C{x + 21:g} {t:g} {x + 21:g} {t + 14:g} {x:g} {t + 14:g}")
        self.path(" ".join(parts), color=NAVY, weight=2.3)

    def motor(self, x: float, y: float) -> None:
        self.circle(x, y, 24, fill=PAPER, weight=2.2)
        self.text(x, y, "M", size=20, bold=True, color=NAVY)

    def dimension(self, start: Point, end: Point, *, color: str = NAVY) -> None:
        """Outward-pointing dimension arrows, with perpendicular end ticks."""
        x1, y1 = start
        x2, y2 = end
        if math.dist(start, end) < 22 or (x1 != x2 and y1 != y2):
            raise ValueError("Expected a horizontal or vertical span of at least 22 px")
        dx, dy = (5, 0) if x1 == x2 else (0, 5)
        for x, y in (start, end):
            self.line((x - dx, y - dy), (x + dx, y + dy), color=color, weight=1.3)
            self.line(((x1 + x2) / 2, (y1 + y2) / 2), (x, y), arrow=True, color=color, weight=1.4)

    def hysteresis(self, low: float, high: float, top: float, bottom: float, *, clockwise: bool) -> None:
        """The increasing-input branch is high for a heater, low for a refrigerator."""
        if high <= low or bottom <= top:
            raise ValueError("Invalid hysteresis window")
        rising, falling = (top, bottom) if clockwise else (bottom, top)
        self.line((low - 42, rising), (high, rising), (high, falling),
                  (low, falling), (low, rising), color=BLUE, weight=2.6)
        self.line((high, falling), (high + 42, falling), color=BLUE, weight=2.6)
        corners = ((low, rising), (high, rising), (high, falling), (low, falling))
        for (x1, y1), (x2, y2) in zip(corners, corners[1:] + corners[:1], strict=True):
            tip = (x1 + 0.68 * (x2 - x1), y1 + 0.68 * (y2 - y1))
            self.line((x1, y1), tip, color=BLUE, weight=2.6, arrow=True)

    def tank(self, left: float, right: float, top: float, bottom: float, level: float) -> None:
        """Open tank with a centered 18 px outlet and a horizontal water surface."""
        if not top < level < bottom or right - left <= 18:
            raise ValueError("Invalid tank dimensions or water level")
        mid = (left + right) / 2
        self.shade((left, level), (right, level), (right, bottom), (left, bottom))
        self.line((left, level), (right, level), color=BLUE, weight=2.2)
        for wall, edge in ((left, mid - 9), (right, mid + 9)):
            self.line((wall, top), (wall, bottom), (edge, bottom), (edge, bottom + 26),
                      color=NAVY, weight=3)

    def svg(self) -> str:
        # Indent only top-level elements. Whitespace between tspans moves labels.
        self.root.text = "\n  "
        for node in self.root:
            node.tail = "\n  "
        self.root[-1].tail = "\n"
        return ET.tostring(self.root, encoding="unicode") + "\n"


def tick(value: float) -> str:
    return f"{value:g}".replace("-", "−")


@dataclass(frozen=True)
class Plot:
    """Map data values to a rectangle, using base-10 frequency on Bode plots."""

    d: Drawing
    left: float
    top: float
    right: float
    bottom: float
    xlim: Point
    ylim: Point
    log_x: bool = False

    def __post_init__(self) -> None:
        if self.left >= self.right or self.top >= self.bottom:
            raise ValueError("Invalid plot rectangle")
        if not self.xlim[0] < self.xlim[1] or not self.ylim[0] < self.ylim[1]:
            raise ValueError("Axis ranges must increase")
        if self.log_x and self.xlim[0] <= 0:
            raise ValueError("Logarithmic frequencies must be positive")

    def x(self, value: float) -> float:
        lo, hi = self.xlim
        if self.log_x:
            fraction = math.log10(value / lo) / math.log10(hi / lo)
        else:
            fraction = (value - lo) / (hi - lo)
        return self.left + (self.right - self.left) * fraction

    def y(self, value: float) -> float:
        lo, hi = self.ylim
        return self.bottom - (self.bottom - self.top) * (value - lo) / (hi - lo)

    def point(self, x: float, y: float) -> Point:
        return self.x(x), self.y(y)

    def axes(
        self, xticks: Iterable[float], yticks: Iterable[float], ylabel: str, *,
        xlabel: str = "t (s)", show_x: bool = True,
    ) -> None:
        d = self.d
        xs = tuple(xticks)
        if self.log_x:
            lo, hi = self.xlim
            for decade in range(math.floor(math.log10(lo)), math.ceil(math.log10(hi))):
                for n in range(1, 10):
                    value = n * 10.0**decade
                    if lo < value < hi and value not in xs:
                        x = self.x(value)
                        d.gridline((x, self.top), (x, self.bottom), minor=True)
        for value in xs:
            x = self.x(value)
            d.gridline((x, self.top), (x, self.bottom))
            if show_x:
                d.line((x, self.bottom), (x, self.bottom + 5), color=SLATE, weight=1.4)
                d.text(x, self.bottom + 18, tick(value), size=15, color=NAVY)
        for value in yticks:
            y = self.y(value)
            d.gridline((self.left, y), (self.right, y))
            d.line((self.left - 5, y), (self.left, y), color=SLATE, weight=1.4)
            d.text(self.left - 11, y, tick(value), size=15, color=NAVY, anchor="end")
        d.line((self.left, self.top), (self.left, self.bottom), (self.right, self.bottom), color=NAVY)
        if ylabel:
            d.text(self.left, self.top - 25, ylabel, anchor="start", bold=True, color=NAVY, size=17)
        if show_x:
            d.text(self.right, self.bottom + 44, xlabel, anchor="end", size=16, color=NAVY)

    def curve(
        self, fn: Callable[[float], float], *, knots: Iterable[float] = (),
        samples: int = 320, color: str = BLUE, weight: float = 2.8, dashed: bool = False,
    ) -> None:
        """Sample uniformly in screen space and include exact extrema and breakpoints."""
        lo, hi = self.xlim
        values = {lo, hi, *knots}
        if samples < 1 or min(values) < lo or max(values) > hi:
            raise ValueError("Invalid curve sampling range")
        for i in range(1, samples):
            f = i / samples
            values.add(lo * (hi / lo)**f if self.log_x else lo + (hi - lo) * f)
        points = [self.point(v, fn(v)) for v in sorted(values)]
        if any(not self.top - 1e-6 <= y <= self.bottom + 1e-6 for _, y in points):
            raise ValueError("Curve outside the vertical axis limits")
        self.d.line(*points, color=color, weight=weight, dashed=dashed)

    def guide(self, start: Point, end: Point, *, color: str = SLATE) -> None:
        self.d.line(self.point(*start), self.point(*end), color=color, weight=1.5, dashed=True)

    def mark(self, x: float, y: float, *, hollow: bool = False) -> None:
        self.d.circle(*self.point(x, y), 4.8, fill=WHITE if hollow else BLUE,
                      color=NAVY if hollow else WHITE, weight=2)

    def band(self, lower: Point, upper: Point, *, opacity: float = 0.12) -> None:
        x1, y1 = self.point(*lower)
        x2, y2 = self.point(*upper)
        self.d.shade((x1, y1), (x1, y2), (x2, y2), (x2, y1), opacity=opacity)


@dataclass(frozen=True)
class SPlane:
    """Complex plane with identical units on the real and imaginary axes."""

    d: Drawing
    ox: float
    oy: float
    scale: float

    def point(self, real: float, imag: float) -> Point:
        return self.ox + real * self.scale, self.oy - imag * self.scale

    def axes(self, xmin: int, xmax: int, ymax: int, *, step: int = 1) -> None:
        if self.scale <= 0 or not xmin < 0 < xmax or ymax <= 0 or step < 1:
            raise ValueError("Invalid complex plane geometry")
        d = self.d
        left, top = self.point(xmin, ymax)
        right, bottom = self.point(xmax, -ymax)
        for real in range(xmin, xmax + 1):
            x = self.point(real, 0)[0]
            d.gridline((x, top), (x, bottom), minor=bool(real % step))
            if not real % step:
                d.text(x, bottom + 17, tick(real), size=14, color=NAVY)
        for imag in range(-ymax, ymax + 1):
            y = self.point(0, imag)[1]
            d.gridline((left, y), (right, y), minor=bool(imag % step))
            if not imag % step:
                d.text(left - 16, y, tick(imag), anchor="end", size=14, color=NAVY)
        d.line((left, self.oy), (right + 12, self.oy), color=NAVY, arrow=True)
        d.line((self.ox, bottom), (self.ox, top - 12), color=NAVY, arrow=True)
        d.text(right + 14, self.oy - 17, "Re(s)", size=15, color=NAVY, bold=True)
        d.text(self.ox + 13, top - 13, "Im(s)", anchor="start", size=15, color=NAVY, bold=True)

    def pole(self, real: float, imag: float, *, r: float = 6, color: str = BLUE) -> None:
        x, y = self.point(real, imag)
        self.d.circle(x, y, r + 1, weight=0)
        for stroke, width in ((WHITE, 5.5), (color, 2.8)):
            for sign in (-1, 1):
                self.d.line((x - r, y - sign * r), (x + r, y + sign * r), color=stroke, weight=width)

    def zero(self, real: float, imag: float) -> None:
        self.d.circle(*self.point(real, imag), 7, color=BLUE, weight=2.6)
