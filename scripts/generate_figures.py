"""Generate the technical illustrations for the ME2009 practice questions."""

import math
from pathlib import Path
from typing import TYPE_CHECKING, Literal
from xml.etree import ElementTree as ET

if TYPE_CHECKING or not __package__:
    from svg_primitives import BLUE, INK, NAVY, SLATE, WHITE, Drawing, Plot, SPlane
else:
    from .svg_primitives import BLUE, INK, NAVY, SLATE, WHITE, Drawing, Plot, SPlane

FIGURES = Path(__file__).resolve().parents[1] / "figures"
PANELS = (22, 399)


def multi_loop() -> Drawing:
    d = Drawing(760, 260, "Mẫu 1.1 — Sơ đồ khối đa vòng")
    y = 130
    d.signal(42, y - 20, "R(s)")
    d.wire((26, y), (84, y))
    d.summer(102, y, "S_{1}", top="+", bottom="−")
    d.wire((120, y), (149, y))
    d.block(191, y, 84, "G_{1}(s)")
    d.wire((233, y), (298, y))
    d.signal(264, y + 21, "P_{1}")
    d.block(341, y, 86, "G_{2}(s)")
    d.wire((384, y), (460, y))
    d.signal(420, y - 21, "P_{2}")
    d.block(505, y, 90, "G_{3}(s)")
    d.wire((550, y), (601, y))
    d.summer(619, y, "S_{2}", top="+")
    d.wire((637, y), (734, y))
    d.signal(705, y - 19, "Y(s)")

    # H1 and G4 share a tap at P1. The lower feedback tap belongs to P2 only.
    d.line((264, y), (264, 48))
    d.wire((264, 48), (226, 48), secondary=True)
    d.block(183, 48, 86, "H_{1}(s)")
    d.wire((140, 48), (102, 48), (102, y - 18), secondary=True)
    d.wire((264, 48), (397, 48))
    d.block(445, 48, 96, "G_{4}(s)")
    d.wire((493, 48), (619, 48), (619, y - 18))
    d.wire((420, y), (420, 212), (312, 212), secondary=True)
    d.block(264, 212, 96, "H_{2}(s)")
    d.wire((216, 212), (102, 212), (102, y + 18), secondary=True)
    for point in ((264, y), (264, 48), (420, y)):
        d.dot(*point)
    return d


def prefilter_loop() -> Drawing:
    d = Drawing(760, 194, "Mẫu 1.2 — Vòng điều khiển có khâu tiền xử lý")
    y = 59
    d.signal(46, y - 19, "R(s)")
    d.wire((26, y), (76, y))
    d.block(119, y, 86, "H_{1}(s)")
    d.wire((162, y), (240, y))
    d.signal(187, y - 20, "X_{1}(s)")
    d.summer(258, y, bottom="−")
    d.wire((276, y), (348, y))
    d.signal(310, y - 20, "E(s)")
    d.block(392, y, 88, "C(s)")
    d.wire((436, y), (523, y))
    d.signal(479, y - 20, "U(s)")
    d.block(567, y, 88, "G(s)")
    d.wire((611, y), (734, y))
    d.signal(703, y - 20, "Y(s)")
    d.wire((654, y), (654, 146), (505, 146), secondary=True)
    d.dot(654, y)
    d.block(456, 146, 98, "H_{2}(s)")
    d.wire((407, 146), (258, 146), (258, y + 18), secondary=True)
    d.signal(333, 126, "X_{2}(s)")
    return d


def prefilter_sfg() -> Drawing:
    d = Drawing(760, 220, "Mẫu 1.2 — Đồ thị dòng tín hiệu trong lời giải")
    y = 63
    for i, label in enumerate(("R", "X_{1}", "E", "U", "Y")):
        d.node(52 + 164 * i, y, label)
    for i, gain in enumerate(("H_{1}", "1", "C", "G")):
        start = 52 + 164 * i
        d.wire((start + 19, y), (start + 145, y))
        d.signal(start + 82, y - 21, gain)
    d.node(544, 176, "X_{2}")
    d.path("M708 82 C708 144 650 176 563 176", color=BLUE, arrow=True, dashed=True)
    d.path("M525 176 C438 176 380 144 380 82", color=BLUE, arrow=True, dashed=True)
    d.signal(693, 169, "H_{2}")
    d.signal(395, 169, "−1")
    return d


def nested_negative() -> Drawing:
    d = Drawing(760, 270, "Câu 1 — Hai vòng hồi tiếp âm lồng nhau")
    y = 55
    d.signal(41, y - 20, "R(s)")
    d.wire((26, y), (82, y))
    d.summer(100, y, "Σ_{0}", bottom="−")
    d.wire((118, y), (169, y))
    d.summer(187, y, "Σ_{1}", bottom="−")
    d.wire((205, y), (234, y))
    d.fraction(310, y, 152, "G_{1}(s)", "6", "s + 2")
    d.wire((386, y), (473, y))
    d.fraction(545, y, 144, "G_{2}(s)", "2", "s + 3")
    d.wire((617, y), (734, y))
    d.signal(707, y - 18, "Y(s)")
    d.wire((423, y), (423, 144), (367, 144), secondary=True)
    d.block(306, 144, 122, "H_{1}(s) = 1")
    d.wire((245, 144), (187, 144), (187, y + 18), secondary=True)
    d.wire((664, y), (664, 222), (458, 222), secondary=True)
    d.block(390, 222, 136, "H_{2}(s) = 0.5")
    d.wire((322, 222), (100, 222), (100, y + 18), secondary=True)
    d.dot(423, y)
    d.dot(664, y)
    return d


def parallel_paths() -> Drawing:
    d = Drawing(760, 218, "Câu 2 — Hai nhánh song song và một khối nối tiếp")
    y = 109
    d.signal(48, y - 19, "R(s)")
    d.line((26, y), (93, y))
    for level, index, num, den, end in ((53, 1, "2", "s + 1", 91), (165, 2, "1", "s + 3", 127)):
        d.wire((93, y), (93, level), (151, level))
        d.fraction(232, level, 162, f"G_{{{index}}}(s)", num, den)
        d.wire((313, level), (405, level), (405, end))
    d.dot(93, y)
    d.summer(405, y, left="", top="+", bottom="−")
    d.wire((423, y), (471, y))
    d.fraction(552, y, 162, "G_{3}(s)", "s + 3", "s + 2")
    d.wire((633, y), (734, y))
    d.signal(705, y - 19, "Y(s)")
    return d


def panels(title: str, height: int = 258, headings: tuple[str, str] = ("Trước", "Sau")) -> Drawing:
    d = Drawing(780, height, title)
    for x, heading in zip(PANELS, headings, strict=True):
        d.rect(x, 22, 359, height - 44, color=SLATE, fill=WHITE, radius=7, weight=1.3)
        d.text(x + 179.5, 47, heading, size=18, bold=True, color=NAVY)
    return d


def move_summer(*, forward: bool) -> Drawing:
    number, source, num, den = (3, "R(s)", "s + 2", "s + 5") if forward else (
        7, "U_{1}(s)", "s + 4", "s + 2",
    )
    d = panels(f"Câu {number} — Dời khối qua điểm cộng")
    y = 105
    for index, x in enumerate(PANELS):
        block_first = (index == 0) == forward
        sx = x + (259 if block_first else 102)
        gx = x + (137 if block_first else 220)
        d.signal(x + 36, y - 20, source)
        d.signal(x + 321, y - 20, "Y(s)")
        d.fraction(gx, y, 132, "G(s)", num, den)
        d.summer(sx, y, bottom="−")
        if block_first:
            d.wire((x + 17, y), (gx - 66, y))
            d.wire((gx + 66, y), (sx - 18, y))
            d.wire((sx + 18, y), (x + 341, y))
        else:
            d.wire((x + 17, y), (sx - 18, y))
            d.wire((sx + 18, y), (gx - 66, y))
            d.wire((gx + 66, y), (x + 341, y))
        d.signal(sx - 13, 209, "X(s)", anchor="end")
        if index == 0:
            d.wire((sx, 216), (sx, y + 18))
        else:
            d.wire((sx, 216), (sx, 188))
            d.block(sx, 170, 70, "?", height=36, unknown=True)
            d.wire((sx, 152), (sx, y + 18))
    return d


def move_takeoff(*, forward: bool) -> Drawing:
    number = 4 if forward else 9
    d = panels(f"Câu {number} — Dời khối qua điểm rẽ nhánh", height=258 if forward else 324)
    y = 103
    for index, x in enumerate(PANELS):
        block_first = (index == 0) == forward
        tap = x + (258 if block_first else 101)
        gx = x + (139 if block_first else 220)
        num, den = ("4", "s + 1") if forward else ("5", "s + 4")
        d.signal(x + 37, y - 20, "U(s)")
        d.signal(x + 321, y - 20, "Y(s)")
        d.fraction(gx, y, 134, "G(s)", num, den)
        d.wire((x + 17, y), (gx - 67, y))
        d.wire((gx + 67, y), (x + 341, y))
        start = y
        if index == 1:
            d.wire((tap, start), (tap, 139))
            d.block(tap, 157, 70, "?", height=36, unknown=True)
            start = 175
        if not forward:
            d.wire((tap, start), (tap, 196))
            d.fraction(tap, 225, 144, "G_{4}(s)", "10", "s + 4")
            start = 254
        bottom = d.height - 40
        d.wire((tap, start), (tap, bottom))
        d.dot(tap, y)
        d.signal(tap + 14, bottom - 10, "Z(s)", anchor="start")
    return d


def loop_comparison(*, to_sfg: bool) -> Drawing:
    if to_sfg:
        d = panels("Câu 6 — Sơ đồ khối và đồ thị dòng tín hiệu", 264, ("Sơ đồ khối", "SFG"))
    else:
        d = panels("Câu 5 — Chuyển về hồi tiếp đơn vị", 264)
    x, b = PANELS
    y, back = 105, 192
    d.signal(x + 26, y - 24, "R(s)")
    d.wire((x + 12, y), (x + 63, y))
    d.summer(x + 81, y, bottom="−")
    d.wire((x + 99, y), (x + 125, y))
    num, den = ("10", "s + 5") if to_sfg else ("4", "s + 3")
    d.fraction(x + 194, y, 138, "G(s)", num, den)
    d.wire((x + 263, y), (x + 342, y))
    d.signal(x + 322, y - 20, "Y(s)")
    d.wire((x + 285, y), (x + 285, back), (x + 250, back), secondary=True)
    d.dot(x + 285, y)
    if to_sfg:
        d.block(x + 182, back, 136, "H(s) = 0.2")
    else:
        d.fraction(x + 182, back, 136, "H(s)", "s + 1", "2")
    d.wire((x + 114, back), (x + 81, back), (x + 81, y + 18), secondary=True)

    if to_sfg:
        for dx, label in ((49, "R"), (180, "E"), (311, "Y")):
            d.node(b + dx, y, label)
        d.wire((b + 68, y), (b + 161, y))
        d.wire((b + 199, y), (b + 292, y))
        d.signal(b + 114, y - 19, "1")
        d.signal(b + 246, y - 19, "G")
        d.path(
            f"M{b + 311} 124 C{b + 311} 210 {b + 180} 210 {b + 180} 124",
            color=BLUE, arrow=True, dashed=True,
        )
        d.signal(b + 246, 209, "w_{YE} = ?")
    else:
        d.signal(b + 24, y - 31, "R(s)")
        d.wire((b + 12, y), (b + 42, y))
        d.block(b + 81, y, 78, "F(s) = ?", size=16, unknown=True)
        d.wire((b + 120, y), (b + 143, y))
        d.summer(b + 161, y, bottom="−")
        d.wire((b + 179, y), (b + 199, y))
        d.block(b + 249, y, 100, "G_{eq}(s) = ?", size=16, unknown=True)
        d.wire((b + 299, y), (b + 346, y))
        d.signal(b + 325, y - 21, "Y(s)")
        d.wire((b + 315, y), (b + 315, back), (b + 289, back), secondary=True)
        d.dot(b + 315, y)
        d.block(b + 238, back, 102, "H_{eq} = 1")
        d.wire((b + 187, back), (b + 161, back), (b + 161, y + 18), secondary=True)
    return d


def nested_mixed() -> Drawing:
    d = Drawing(760, 276, "Câu 8 — Hai vòng cùng lấy tín hiệu ở ngõ ra")
    y = 55
    d.signal(42, y - 20, "R(s)")
    d.wire((26, y), (86, y))
    d.summer(104, y, "S_{1}", bottom="−")
    d.wire((122, y), (165, y))
    d.fraction(247, y, 164, "G_{1}(s)", "2", "s + 1")
    d.wire((329, y), (372, y))
    d.summer(390, y, "S_{2}", bottom="+")
    d.wire((408, y), (437, y))
    d.fraction(514, y, 154, "G_{2}(s)", "5", "s + 4")
    d.wire((591, y), (734, y))
    d.signal(706, y - 18, "Y(s)")
    d.line((642, y), (642, 150), color=BLUE, dashed=True)
    d.wire((642, 150), (580, 150), secondary=True)
    d.block(515, 150, 130, "H_{2} = 0.2")
    d.wire((450, 150), (390, 150), (390, y + 18), secondary=True)
    d.wire((642, 150), (642, 228), (433, 228), secondary=True)
    d.block(368, 228, 130, "H_{1} = 1")
    d.wire((303, 228), (104, 228), (104, y + 18), secondary=True)
    d.dot(642, y)
    d.dot(642, 150)
    return d


def shared_summer() -> Drawing:
    d = Drawing(760, 260, "Câu 10 — Hai nhánh hồi tiếp về cùng điểm cộng")
    y = 130
    d.signal(41, y - 20, "R(s)")
    d.wire((26, y), (82, y))
    d.summer(100, y, top="−", bottom="−")
    d.wire((118, y), (190, y))
    d.signal(154, y - 20, "E(s)")
    d.fraction(265, y, 150, "G_{1}(s)", "1", "s + 1")
    d.wire((340, y), (435, y))
    d.signal(386, y + 21, "V(s)")
    d.fraction(512, y, 154, "G_{2}(s)", "4", "s + 2")
    d.wire((589, y), (734, y))
    d.signal(706, y - 19, "Y(s)")
    d.wire((386, y), (386, 48), (300, 48), secondary=True)
    d.block(243, 48, 114, "H_{1} = 1")
    d.wire((186, 48), (100, 48), (100, y - 18), secondary=True)
    d.wire((651, y), (651, 212), (441, 212), secondary=True)
    d.block(376, 212, 130, "H_{2} = 0.5")
    d.wire((311, 212), (100, 212), (100, y + 18), secondary=True)
    d.dot(386, y)
    d.dot(651, y)
    return d


def clamp_drill() -> Drawing:
    d = Drawing(640, 294, "Mẫu 4.1 — Trình tự kẹp và khoan")
    x = 175
    d.step(x, 50, "Step 0", width=112, initial=True)
    d.text(258, 50, "Chờ", size=17, anchor="start", color=SLATE)
    for i, (condition, action) in enumerate((("Start AND Part", "Clamp"), ("Clamped", "Drill")), 1):
        y = 50 + 96 * i
        d.line((x, y - 74), (x, y - 22))
        d.transition(x, y - 48, f"T{i} = {condition}")
        d.step(x, y, f"Step {i}", width=112, action=f"Action {i}: {action}", action_width=228)
    return d


def sequential_loop(*, tank: bool) -> Drawing:
    actions: tuple[str, ...]
    conditions: tuple[str, ...]
    if tank:
        d = Drawing(660, 354, "Câu 32 — Trình tự điều khiển hai van bồn chứa")
        idle = "Nghỉ"
        actions = ("Y_inlet = ON", "Y_outlet = ON")
        conditions = ("Start AND Level = LOW", "Level = HIGH", "Level = LOW")
    else:
        d = Drawing(660, 446, "Mẫu 4.2 — Chu trình băng tải và cơ cấu đẩy")
        idle = "Idle"
        actions = ("Convey", "Push", "Retract")
        conditions = ("T1: Part_sensor", "T2: At_pusher", "T3: Limit_ext", "T4: Limit_ret")
    x = 241
    d.step(x, 72, "S0", initial=True)
    d.text(x + 67, 72, idle, anchor="start", color=SLATE, size=17, mono=not tank)
    for i, condition in enumerate(conditions):
        y = 72 + 92 * i
        d.transition(x, y + 46, condition)
        if i < len(actions):
            d.line((x, y + 22), (x, y + 70))
            d.step(x, y + 92, f"S{i + 1}", action=actions[i], action_width=194)
    bottom = d.height - 26
    d.line((x, bottom - 50), (x, bottom), (133, bottom), (133, 26), (x, 26))
    d.wire((x, 26), (x, 50))
    return d


def masked_branches(*, selection: bool) -> Drawing:
    """Draw only the connections to each blank. No branch bars exist underneath."""
    number = 37 if selection else 34
    d = Drawing(740, 416, f"Câu {number} — Điền ký hiệu rẽ nhánh và hội tụ")
    d.step(370, 48, "S1")
    d.step(370, 368, "S4")
    split, join = (106, 310) if selection else (130, 286)
    d.line((370, 70), (370, split - 18))
    d.line((370, join + 18), (370, 346))
    for y in (split, join):
        d.block(370, y, 584, "?", height=36, unknown=True, size=20)
    if not selection:
        d.transition(370, 91, "T1")
        d.transition(370, 325, "T2")
    actions = ("Đẩy kim loại", "Đẩy nhựa") if selection else ("Dán nhãn", "Đóng dấu")
    for i, x in enumerate((155, 472)):
        d.line((x, split + 18), (x, 186))
        d.step(x, 208, f"S{i + 2}", action=actions[i], width=76, action_width=158)
        d.line((x, 230), (x, join - 18))
        if selection:
            d.transition(x, 155, ("Metal = 1", "NOT(Metal) = 1")[i])
            d.transition(x, 261, ("Done_left", "Done_right")[i])
    return d


def interlock() -> Drawing:
    d = Drawing(740, 248, "Câu 35 — Mạch khóa liên động quay thuận và quay nghịch")
    for x in (45, 695):
        d.line((x, 26), (x, 222), weight=3.4)
    for i, y in enumerate((74, 174)):
        d.line((45, y), (154, y))
        d.line((176, y), (333, y))
        d.line((355, y), (541, y))
        d.line((591, y), (695, y))
        for x in (154, 176, 333, 355):
            d.line((x, y - 16), (x, y + 16), weight=2.4)
        d.line((328, y + 19), (360, y - 19), weight=2.2)
        for x, name, kind in ((165, ("FWD", "REV")[i], "NO"), (344, f"K{2 - i}", "NC")):
            d.text(x, y - 32, name, bold=True, mono=True, color=NAVY)
            d.text(x, y + 32, kind, size=15, mono=True, color=SLATE)
        d.path(f"M550 {y - 19} Q532 {y} 550 {y + 19} M582 {y - 19} Q600 {y} 582 {y + 19}", weight=2.2)
        d.text(566, y, f"K{i + 1}", bold=True, mono=True, color=NAVY)
        d.text(566, y + 32, ("Quay thuận", "Quay nghịch")[i], size=16, color=NAVY)
    return d


def traffic_lights() -> Drawing:
    d = Drawing(760, 536, "Câu 40 — Chu trình đèn xe và yêu cầu qua đường")
    d.text(207, 35, "Bắt đầu RED tại t = 0 s", color=NAVY, size=18, bold=True)
    d.text(543, 35, "Nhấn nút tại t = 10 s", color=NAVY, size=18, bold=True)
    d.line((88, 57), (672, 57), color=SLATE, weight=1.1)
    d.wire((286, 492), (57, 492), (57, 81), (380, 81), (380, 103))
    d.wire((380, 103), (207, 103), (207, 160))
    d.wire((380, 103), (484, 103), (484, 160))
    d.dot(380, 103)
    d.text(227, 129, "Đầu pha RED", size=16, color=SLATE, anchor="start")
    d.transition(484, 122, "Ped_req = 1")
    d.text(512, 143, "từ chu kỳ trước", anchor="start", color=SLATE, size=16)
    d.block(207, 180, 178, "RED   25 s", height=40)
    d.block(484, 180, 180, "Walk   15 s", height=40)
    d.wire((484, 200), (484, 222))
    d.block(484, 242, 180, "Flash   5 s", height=40)
    d.wire((484, 262), (484, 284))
    d.block(484, 304, 180, "Don't Walk", height=40)
    d.wire((207, 200), (207, 348))
    d.wire((484, 324), (484, 348))
    d.block(380, 368, 520, "Điều kiện hội tụ AND  ?", height=40, unknown=True)
    d.wire((380, 388), (380, 410))
    d.block(380, 430, 188, "GREEN   20 s", height=40)
    d.wire((380, 450), (380, 472))
    d.block(380, 492, 188, "YELLOW   5 s", height=40)
    return d


def line_key(
    d: Drawing, x: float, y: float, label: str, *, color: str = BLUE, dashed: bool = False,
) -> None:
    d.line((x, y), (x + 34, y), color=color, weight=1.8 if dashed else 2.8, dashed=dashed)
    d.text(x + 43, y, label, anchor="start", size=16, color=NAVY)


def first_order_step() -> Drawing:
    d = Drawing(760, 358, "Mẫu 2.1 — Đáp ứng nấc và các mốc thời gian")
    tau, final = 0.8, 5.0
    ts = 4 * tau

    def response(t: float) -> float:
        return -final * math.expm1(-t / tau)

    p = Plot(d, 66, 58, 718, 282, (0, 4.5), (0, 5.6))
    p.axes([i / 2 for i in range(10)], range(6), "y(t)")
    line_key(d, 256, 33, "y(t) = 5(1 − e^{−t/0.8})")
    line_key(d, 572, 33, "y_{ss} = 5.0", color=SLATE, dashed=True)
    p.guide((0, final), (4.5, final))
    p.guide((0, response(tau)), (tau, response(tau)))
    for t in (tau, ts):
        p.guide((t, 0), (t, response(t)))
    p.curve(response, knots=[tau, ts])
    for t in (tau, ts):
        p.mark(t, response(t))
    d.text(p.x(tau) + 20, p.y(response(tau)) + 7, "3.16 ≈ 63.2% y_{ss}",
           anchor="start", color=NAVY, size=17, bold=True)
    d.text(p.x(tau) + 13, 254, "τ = 0.8 s", anchor="start", color=BLUE, size=17)
    d.text(p.x(ts) + 13, 254, "T_{s} ≈ 4τ = 3.2 s", anchor="start", color=BLUE, size=17)
    return d


def second_order_step(*, measured: bool) -> Drawing:
    title = "Câu 19 — Đáp ứng nấc thực nghiệm" if measured else "Mẫu 2.2 — Đáp ứng nấc bậc hai"
    d = Drawing(760, 358, title)
    gain, end = (2.0, 2.5) if measured else (1.0, 3.0)
    sigma, wd = 2.0, math.sqrt(5**2 - 2**2)
    tp = math.pi / wd

    def response(t: float) -> float:
        wave = math.cos(wd * t) + sigma / wd * math.sin(wd * t)
        return gain * (1 - math.exp(-sigma * t) * wave)

    peak = response(tp)
    p = Plot(d, 66, 58, 718, 282, (0, end), (0, 1.5 * gain))
    p.axes([i / 2 for i in range(int(end * 2) + 1)], [gain * i / 4 for i in range(7)], "y(t)")
    if measured:
        line_key(d, 560, 33, "y_{ss} = 2.0", color=SLATE, dashed=True)
        caption = f"t_{{p}} = {tp:.3f} s,  y_{{peak}} = {peak:.3f}"
    else:
        ts = 4 / sigma
        p.band((0, 0.98), (end, 1.02), opacity=0.24)
        p.guide((ts, 0), (ts, 1.02))
        d.text(p.x(ts) + 15, 254, "t_{s}(2%) ≈ 2.00 s", anchor="start", size=17, color=BLUE)
        d.shade((489, 26), (523, 26), (523, 40), (489, 40), opacity=0.24)
        d.text(532, 33, "Dải ±2%  [0.98, 1.02]", anchor="start", size=16, color=NAVY)
        caption = f"t_{{p}} ≈ {tp:.2f} s,  y_{{peak}} ≈ {peak:.3f},  POT ≈ {(peak - 1) * 100:.1f}%"
    p.guide((0, gain), (end, gain))
    p.guide((tp, 0), (tp, peak))
    p.curve(response, knots=[tp, 2 * tp, 3 * tp])
    p.mark(tp, peak)
    d.text(p.x(tp) + 15, p.y(peak) - 14, caption, anchor="start", size=17, color=NAVY, bold=True)
    return d


def mass_spring_damper() -> Drawing:
    d = Drawing(740, 280, "Câu 17 — Cơ hệ lò xo, giảm chấn và khối lượng")
    d.line((64, 38), (64, 237), (684, 237), weight=2.6)
    for y in range(42, 238, 13):
        d.line((43, y + 15), (64, y), color=SLATE, weight=1.5)
    for x in range(80, 685, 16):
        d.line((x - 12, 249), (x, 237), color=SLATE, weight=1.3)
    d.spring(64, 385, 100)
    d.dashpot(64, 385, 178)
    d.text(225, 62, "k = 50 N/m", color=NAVY, size=19)
    d.text(225, 216, "c = 8 N·s/m", color=NAVY, size=19)
    d.rect(385, 66, 170, 145, radius=2, weight=2.2)
    d.text(470, 138, "m = 2 kg", bold=True, size=21, color=NAVY)
    for x in (421, 519):
        d.circle(x, 224, 13, weight=2.2)
        d.circle(x, 224, 3, weight=0, fill=NAVY)
    d.line((470, 66), (470, 36), dashed=True, color=SLATE, weight=1.4)
    d.line((470, 36), (582, 36), arrow=True)
    d.text(596, 36, "x(t)", size=19, anchor="start")
    d.line((555, 138), (690, 138), color=BLUE, weight=2.8, arrow=True)
    d.text(625, 114, "F(t)", color=BLUE, size=20, bold=True)
    return d


def reaction_curve(*, example: bool) -> Drawing:
    """Illustrate the measured tangent with a delayed, critically damped step."""
    label = "Mẫu 3.2" if example else "Câu 27"
    d = Drawing(760, 378, f"{label} — Đường cong phản ứng và tiếp tuyến tại điểm uốn")
    lag, span, gain = (1.5, 8.0, 4.0) if example else (0.8, 4.0, 2.0)
    # At u = 1 the derivative is gain / span. Shift its intercept to lag.
    delay = lag - span * (3 / math.e - 1)
    inflection = delay + span / math.e
    end = span * 2

    def response(t: float) -> float:
        u = max(0.0, (t - delay) * math.e / span)
        return gain * (1 - (1 + u) * math.exp(-u))

    p = Plot(d, 69, 60, 718, 273, (0, end), (0, gain * 1.2))
    xs = [0, lag, 4, 6, 8, 9.5, 12, 14, 16] if example else [0, lag, 2, 3, 4, 4.8, 6, 7, 8]
    p.axes(xs, [gain * i / 4 for i in range(5)], "y(t)")
    line_key(d, 143, 35, "y(t) khi Δu = 1")
    line_key(d, 331, 35, "Tiếp tuyến", color=INK)
    line_key(d, 546, 35, "y_{ss} = 4.0" if example else "Δy = 2.0", color=SLATE, dashed=True)
    p.guide((0, gain), (end, gain))
    p.guide((lag + span, 0), (lag + span, gain))
    p.curve(response, knots=[delay, inflection])
    d.line(p.point(lag, 0), p.point(lag + 1.12 * span, 1.12 * gain), weight=2.1)
    p.mark(inflection, response(inflection))
    p.mark(lag, 0, hollow=True)
    p.mark(lag + span, gain, hollow=True)
    if example:
        d.text(p.x(lag + span) + 52, p.y(gain) - 17, "L + T = 9.5 s", size=17, color=NAVY, anchor="start")
        d.text(p.x(lag + span * 0.45), p.y(gain * 0.68), "R = ?", size=18, color=NAVY, bold=True)
    a, b, c = p.left, p.x(lag), p.x(lag + span)
    for x in (a, b, c):
        d.line((x, 307), (x, 328), color=SLATE, weight=1.4)
    for x1, x2 in ((a, b), (b, c)):
        mid = (x1 + x2) / 2
        for x in (x1, x2):
            d.line((mid, 318), (x, 318), arrow=True, color=NAVY, weight=1.5)
    d.text((a + b) / 2, 344, f"L = {lag:g} s", size=17, color=NAVY)
    d.text((b + c) / 2, 344, "T = ?" if example else "T = 4.0 s", size=17, color=NAVY, bold=True)
    return d


def discrete_pid() -> Drawing:
    d = Drawing(780, 370, "Câu 29 — Vòng PID rời rạc và đối tượng Euler")

    def branch(x: int, y: int, width: int, name: str, formula: str, size: int = 17) -> None:
        d.rect(x, y - 22, width, 44, radius=3)
        d.line((x + 28, y - 22), (x + 28, y + 22), color=NAVY, weight=1.4)
        d.text(x + 14, y, name, color=NAVY, size=17, bold=True)
        d.text(x + 14 + width / 2, y, formula, size=size, color=NAVY)

    d.signal(35, 126, "r")
    d.wire((26, 146), (73, 146))
    d.summer(91, 146, bottom="−")
    d.wire((109, 146), (170, 146))
    d.signal(128, 124, "e(k)")
    d.wire((151, 146), (151, 51), (248, 51))
    d.dot(151, 146)
    branch(248, 51, 130, "P", "K_{p} e(k)")
    d.wire((378, 51), (506, 51), (506, 128))
    branch(170, 146, 194, "I", "integ = integ_{prev} + e·dt", size=15)
    d.wire((364, 146), (382, 146))
    d.block(423, 146, 82, "K_{i}·integ", size=17)
    d.wire((464, 146), (488, 146))
    d.summer(506, 146, "Σ_{u}", top="+", bottom="−")
    d.wire((524, 146), (574, 146))
    d.signal(550, 124, "u(k)")
    d.rect(574, 96, 180, 100, radius=3)
    d.text(664, 116, "Euler", size=17, color=NAVY, bold=True)
    d.text(664, 145, "y(k+1) = y(k)", size=17, color=NAVY)
    d.text(664, 173, "+ dt·(u − y(k))/τ", size=17, color=NAVY)
    # The state update produces y(k+1). Both feedback paths consume y(k).
    d.wire((664, 196), (664, 246))
    d.signal(678, 219, "y(k+1)", anchor="start")
    d.block(664, 268, 82, "z^{−1}")
    d.wire((664, 290), (664, 337), (91, 337), (91, 164), secondary=True)
    d.signal(592, 316, "y(k)")
    d.dot(506, 337)
    d.wire((506, 337), (506, 270), secondary=True)
    branch(384, 248, 216, "D", "K_{d} (y(k) − y_{prev}) / dt")
    d.wire((506, 226), (506, 164))
    return d


def parallel_feedback() -> Drawing:
    d = Drawing(740, 286, "Câu 57 — Hai khâu song song trong vòng hồi tiếp")
    d.signal(46, 96, "R(s)")
    d.wire((26, 116), (92, 116))
    d.summer(110, 116, "Σ_{1}", bottom="−")
    d.line((128, 116), (192, 116))
    d.dot(192, 116)
    for i, (y, num, den) in enumerate(((55, "4", "s + 1"), (177, "2", "s + 3")), 1):
        d.wire((192, 116), (192, y), (285, y))
        d.fraction(362, y, 154, f"G_{{{i}}}(s)", num, den)
        d.wire((439, y), (539, y), (539, 98 if i == 1 else 134))
    d.summer(539, 116, "Σ_{2}", left="", top="+", bottom="+")
    d.wire((557, 116), (714, 116))
    d.signal(688, 96, "Y(s)")
    d.dot(623, 116)
    d.wire((623, 116), (623, 240), (423, 240), secondary=True)
    d.block(362, 240, 122, "H(s) = 1")
    d.wire((301, 240), (110, 240), (110, 134), secondary=True)
    return d


def pole_zero_map() -> Drawing:
    d = Drawing(700, 394, "Câu 59 — Cực và điểm không trên mặt phẳng s")
    s = SPlane(d, 312, 193, 30)
    s.axes(-8, 4, 5)
    s.zero(-4, 0)
    for imag in (-4, 4):
        s.pole(-2, imag)
    d.text(493, 99, "G(0) = 5", size=21, bold=True, anchor="start", color=NAVY)
    d.line((493, 128), (657, 128), color=SLATE, weight=1.2)
    d.text(493, 167, "○  Điểm không", size=18, color=NAVY, anchor="start", bold=True)
    d.text(515, 198, "s = −4", color=BLUE, anchor="start")
    d.text(493, 251, "×  Cặp cực", size=18, color=NAVY, anchor="start", bold=True)
    d.text(515, 282, "s = −2 ± j4", color=BLUE, anchor="start")
    return d


def four_pole_sets() -> Drawing:
    d = Drawing(760, 606, "Câu 63 — Bốn tập cực trên cùng tỉ lệ tọa độ")
    sets = (
        ("I", [(-1, 0), (-2, 3), (-2, -3)]),
        ("II", [(0, 0), (-2, 0), (-5, 0)]),
        ("III", [(0, 0), (0, 0), (-3, 0)]),
        ("IV", [(0, 4), (0, -4), (-1, 0)]),
    )
    for i, (roman, poles) in enumerate(sets):
        ox, oy = 226 + 378 * (i % 2), 154 + 295 * (i // 2)
        s = SPlane(d, ox, oy, 22)
        s.axes(-7, 4, 5)
        d.text(ox - 154, oy - 122, f"({roman})", size=18, bold=True, color=NAVY, anchor="start")
        for pole in dict.fromkeys(poles):
            s.pole(*pole, r=5)
            count = poles.count(pole)
            if count > 1:
                x, y = s.point(*pole)
                d.text(x + 12, y - 18, f"×{count}", anchor="start", color=NAVY, bold=True, size=16)
    return d


def design_boundaries(name: Literal["Mẫu 8.2", "Câu 71", "Câu 77"]) -> Drawing:
    d = Drawing(760, 446, f"{name} — Các ràng buộc trên mặt phẳng s")
    solution = name == "Câu 71"
    if solution:
        radius, zeta = 3.6, math.log(10) / math.hypot(math.log(10), math.pi)
    elif name == "Mẫu 8.2":
        radius, zeta = 4.0, 0.69
    else:
        radius, zeta = 5.0, 0.50
    s = SPlane(d, 316, 220, 22)
    s.axes(-11, 7, 8, step=2)
    theta = math.acos(zeta)
    slope = math.tan(theta)
    edge = -8 / slope
    if solution:
        # Re <= -4 already implies |s| >= 3.6. Clip the damping wedge at Re = -4.
        region = [(-11, 8), (edge, 8), (-4, 4 * slope), (-4, -4 * slope), (edge, -8), (-11, -8)]
        d.shade(*(s.point(x, y) for x, y in region), opacity=0.19)
    d.line(s.point(-4, -8), s.point(-4, 8), color=SLATE, weight=2.2, dashed=True)
    d.circle(s.ox, s.oy, radius * s.scale, fill="none", color=BLUE, weight=2.3)
    d.line(s.point(edge, 8), s.point(0, 0), s.point(edge, -8), color=INK, weight=2.1)

    # The legend stays outside the graph so that no boundary or candidate is obscured.
    line_key(d, 532, 86, "Re(s) ≤ −4.0" if solution else "Re(s) = −4.0", color=SLATE, dashed=True)
    line_key(d, 532, 156, f"ω_{{n}} {'≥' if solution else '='} {radius:.1f}")
    line_key(d, 532, 226, f"ζ {'≥' if solution else '='} {zeta:.2f}", color=INK)
    angle = f"θ {'≤' if solution else '≈'} {math.degrees(theta):.1f}°"
    d.text(575, 256, "θ = ±60°" if name == "Câu 77" else angle, size=16, anchor="start", color=NAVY)
    if solution:
        d.text(575, 116, "σ ≥ 4.0", size=16, color=NAVY, anchor="start")
        d.shade((532, 329), (566, 329), (566, 347), (532, 347), opacity=0.19)
        d.text(575, 338, "Miền khả thi", size=17, color=NAVY, anchor="start", bold=True)
    elif name == "Mẫu 8.2":
        for y in (-5, 5):
            s.pole(-5, y, r=7)
        d.text(532, 338, "×   p_{1,2} = −5 ± j5", size=18, color=BLUE, anchor="start", bold=True)
    else:
        # Each arrow points into the admissible side of its own boundary.
        d.line(s.point(-4, 5.6), s.point(-5.45, 5.6), arrow=True, color=SLATE, weight=2)
        d.line(s.point(3, 4), s.point(3.9, 5.2), arrow=True, color=BLUE, weight=2)
        for sign in (-1, 1):
            d.line(s.point(-2, sign * 2 * slope), s.point(-3.2, sign * (2 * slope - 1.2 / slope)),
                   arrow=True, weight=2)
        d.line((532, 338), (566, 338), color=NAVY, arrow=True)
        d.text(575, 338, "Phía thỏa mãn", size=16, anchor="start", color=NAVY)
    return d


def move_pole() -> Drawing:
    d = Drawing(740, 346, "Câu 80 — Dời cực phụ và giữ nguyên cặp cực trội")
    s = SPlane(d, 584, 171, 42)
    s.axes(-12, 2, 3)
    for imag in (2, -2):
        s.pole(-2, imag)
        d.text(480, s.point(-2, imag)[1], "−2 + j2" if imag > 0 else "−2 − j2",
               size=17, anchor="end", color=NAVY)
    for real, ratio in ((-4, 2), (-10, 5)):
        x, y = s.point(real, 0)
        d.line((x, y), (x, y - 46), color=SLATE, dashed=True, weight=1.4)
        s.pole(real, 0, color=NAVY)
        d.text(x, y + 33, f"p_{{3}} = −{-real}  ({ratio}×)", size=17, color=NAVY)
    d.line((s.point(-4, 0)[0], 125), (s.point(-10, 0)[0], 125),
           dashed=True, arrow=True, color=BLUE, weight=2.4)
    return d


def db(magnitude: float) -> float:
    return 20 * math.log10(magnitude)


def bode_slopes(item: Literal["Mẫu 9.1", "Câu 82", "Câu 88"]) -> Drawing:
    d = Drawing(760, 406, f"{item} — Biên độ Bode và độ dốc từng đoạn")
    # (break frequency, change in dB/dec). All three systems have an integrator.
    breaks: tuple[tuple[int, int], ...]
    if item == "Câu 82":
        gain = 10 / (5 * 100)
        breaks = ((1, 40), (5, -20), (10, -40))
        p = Plot(d, 90, 103, 716, 330, (0.2, 100), (-65, -14), log_x=True)
        yticks = range(-60, -19, 10)
    elif item == "Câu 88":
        gain = 100
        breaks = ((2, -20), (5, 20), (20, -20))
        p = Plot(d, 90, 103, 716, 330, (0.5, 100), (-28, 52), log_x=True)
        yticks = range(-20, 51, 10)
    else:
        gain = 5
        breaks = ((2, -20), (4, 20), (20, -20))
        p = Plot(d, 90, 103, 716, 330, (0.2, 100), (-52, 34), log_x=True)
        yticks = range(-50, 31, 10)
        p.band((4, -52), (20, 34), opacity=0.08)

    def asymptote(w: float) -> float:
        return db(gain / w) + sum(delta * max(0, math.log10(w / wc)) for wc, delta in breaks)

    def exact(w: float) -> float:
        return db(5 * math.hypot(1, w / 4) / (w * math.hypot(1, w / 2) * math.hypot(1, w / 20)))

    corners = [wc for wc, _ in breaks]
    xticks = sorted({p.xlim[0], 0.5, 1, 2, *corners, 10, 20, 50, 100})
    p.axes(xticks, yticks, "", xlabel="ω (rad/s)")
    d.text(p.left, 34, "Biên độ (dB)", anchor="start", color=NAVY, bold=True, size=17)
    line_key(d, 296, 34, "Tiệm cận")
    if item == "Mẫu 9.1":
        line_key(d, 498, 34, "Chính xác", color=INK, dashed=True)
    elif item == "Câu 82":
        d.text(485, 34, "Δ  Thay đổi độ dốc", anchor="start", color=NAVY, size=16)

    # A separate row follows the log-scale intervals, including very narrow ones.
    d.text(p.left - 10, 65, "Độ dốc", anchor="end", size=14, color=NAVY)
    d.text(p.left - 10, 87, "dB/dec", anchor="end", size=14, color=NAVY)
    slope = -20
    bounds = [p.xlim[0], *corners, p.xlim[1]]
    for i, (start, end) in enumerate(zip(bounds[:-1], bounds[1:], strict=True)):
        x1, x2 = p.x(start), p.x(end)
        d.shade((x1, 60), (x2, 60), (x2, 92), (x1, 92), opacity=0.06 if i % 2 else 0.13)
        label = f"{slope:+d}".replace("-", "−") if slope else "0"
        d.text((x1 + x2) / 2, 76, label, size=17, color=NAVY, bold=True)
        if i < len(breaks):
            slope += breaks[i][1]
            d.line((x2, 60), (x2, 92), color=SLATE, weight=1.1)
    for w in corners:
        p.guide((w, p.ylim[0]), (w, asymptote(w)))
    p.curve(asymptote, samples=1, knots=corners, weight=3)
    if item == "Mẫu 9.1":
        p.curve(exact, knots=corners, color=INK, weight=1.6, dashed=True)
    for w in corners:
        p.mark(w, asymptote(w), hollow=True)
    if item == "Câu 82":
        for (w, delta), dx in zip(breaks, (0, -20, 24), strict=True):
            label = f"Δ {delta:+d}".replace("-", "−")
            offset = 26 if w == 1 else 15
            d.text(p.x(w) + dx, p.y(asymptote(w)) - offset, label, color=NAVY, size=15, bold=True)
        p.guide((20, p.ylim[0]), (20, asymptote(20)), color=BLUE)
        p.mark(20, asymptote(20))
        d.text(p.x(20) + 11, p.y(asymptote(20)) - 13, "ω = 20 rad/s", size=16,
               anchor="start", color=NAVY, bold=True)
    else:
        p.guide((1, p.ylim[0]), (1, asymptote(1)), color=BLUE)
        p.mark(1, asymptote(1))
        for w in ([1] if item == "Mẫu 9.1" else [1, *corners]):
            label = f"{asymptote(w):.2f} dB"
            d.text(p.x(w) + 11, p.y(asymptote(w)) - 13, label,
                   anchor="start", size=16, color=NAVY, bold=True)
    return d


def bode_pair(item: Literal["Mẫu 9.2", "Câu 84", "Câu 89"]) -> Drawing:
    d = Drawing(760, 552, f"{item} — Biên độ và pha theo tần số góc")
    if item == "Câu 84":
        end, gain, corner = 100, 20, 5
        ticks = [0.5, 1, 2, 5, 10, 20, 50, 100]
        limits = (-16, 16)
        mag_ticks = range(-15, 16, 5)
        phase_limits = (-90, 0)
        phase_ticks = range(-90, 1, 15)
    else:
        end, gain, corner = (50, 5, 8) if item == "Mẫu 9.2" else (40, 8, 4)
        ticks = [0.5, 1, 2, 4, 8, 10, 20, end]
        limits = (-65, 30)
        mag_ticks = range(-60, 21, 20)
        phase_limits = (-270, -90)
        phase_ticks = range(-270, -89, 45)
    mag = Plot(d, 82, 62, 717, 236, (0.5, end), limits, log_x=True)
    phase = Plot(d, 82, 302, 717, 476, (0.5, end), phase_limits, log_x=True)
    mag.axes(ticks, mag_ticks, "Biên độ (dB)", show_x=False)
    phase.axes(ticks, phase_ticks, "Pha (°)", xlabel="ω (rad/s)")

    def amplitude(w: float) -> float:
        if item == "Câu 84":
            return db(gain / math.hypot(corner, w))
        return db(gain / (w * (1 + (w / corner)**2)))

    def angle(w: float) -> float:
        lag = math.degrees(math.atan2(w, corner))
        return -lag if item == "Câu 84" else -90 - 2 * lag

    crossings = [4, 8] if item == "Mẫu 9.2" else [corner]
    for p in (mag, phase):
        for w in crossings:
            p.guide((w, p.ylim[0]), (w, p.ylim[1]))
    if item == "Câu 84":
        dc = amplitude(0)
        mag.guide((0.5, dc), (end, dc))
        mag.guide((0.5, amplitude(corner)), (end, amplitude(corner)))
        phase.guide((0.5, -45), (end, -45))
    else:
        mag.guide((0.5, 0), (end, 0), color=INK)
        phase.guide((0.5, -180), (end, -180), color=INK)
    mag.curve(amplitude, knots=crossings)
    phase.curve(angle, knots=crossings)
    x = mag.x(corner)
    if item == "Mẫu 9.2":
        d.text(311, 37, "ω_{gc} = 4 rad/s", size=17, color=NAVY)
        d.text(560, 37, "ω_{pc} = 8 rad/s", size=17, color=NAVY)
        g, a = amplitude(8), angle(4)
        d.line(mag.point(8, 0), mag.point(8, g), color=BLUE, weight=3.6)
        d.line(phase.point(4, -180), phase.point(4, a), color=BLUE, weight=3.6)
        d.text(x + 16, mag.y(0) - 19, f"GM ≈ {-g:.2f} dB", anchor="start", bold=True, color=NAVY, size=17)
        d.text(x + 47, mag.y(g) + 1, f"−{-g:.2f} dB", anchor="start", size=16, color=NAVY)
        d.text(phase.x(4) - 17, phase.y(-180) - 17, f"PM ≈ {180 + a:.2f}°", anchor="end",
               bold=True, color=NAVY, size=17)
        d.text(phase.x(4) + 10, phase.y(a) - 16, f"−{-a:.2f}°", anchor="start", size=16, color=NAVY)
    elif item == "Câu 84":
        d.text(500, 37, "ω_{BW} = 5 rad/s", size=17, color=NAVY, bold=True)
        d.line(mag.point(corner, dc), mag.point(corner, amplitude(corner)), color=BLUE, weight=3.2)
        d.text(x + 128, mag.y(dc) - 12, f"DC ≈ {dc:.2f} dB", anchor="start", size=16, color=NAVY)
        d.text(x + 128, mag.y(amplitude(corner)) + 16, f"{amplitude(corner):.2f} dB  (−3 dB)",
               anchor="start", size=16, color=NAVY, bold=True)
        d.text(x + 18, phase.y(-45) - 17, "−45°", size=17, anchor="start", color=NAVY, bold=True)
    else:
        selected = gain / 10**(6 / 20)
        line_key(d, 295, 37, "K_{max} = 8")
        line_key(d, 500, 37, f"K ≈ {selected:.2f}", color=INK, dashed=True)
        mag.curve(lambda w: amplitude(w) + db(selected / gain), knots=crossings,
                  color=INK, dashed=True, weight=2)
        d.line(mag.point(4, 0), mag.point(4, -6), color=BLUE, weight=3.2)
        mag.mark(4, -6, hollow=True)
        d.text(x - 18, mag.y(-6) + 13, "GM = 6 dB", anchor="end", bold=True, size=17, color=NAVY)
        d.text(x + 15, mag.y(0) - 17, "0 dB", anchor="start", size=16, color=NAVY)
        d.text(x + 16, phase.y(-180) - 18, "ω_{pc} = 4 rad/s", anchor="start", bold=True, size=17, color=NAVY)
    for w in crossings:
        mag.mark(w, amplitude(w))
        phase.mark(w, angle(w))
    return d


def bode_phase() -> Drawing:
    d = Drawing(760, 368, "Câu 85 — Pha tiệm cận và pha chính xác")
    p = Plot(d, 82, 62, 716, 292, (0.2, 200), (-195, -75), log_x=True)
    p.axes([0.2, 0.5, 1, 2, 5, 10, 20, 50, 100, 200], range(-180, -89, 15),
           "Pha (°)", xlabel="ω (rad/s)")
    line_key(d, 276, 37, "Tiệm cận")
    line_key(d, 498, 37, "Chính xác", color=INK, dashed=True)

    def approximation(w: float) -> float:
        return -90 - 45 * max(0, min(2, math.log10(w)))

    w = math.sqrt(10)
    a = approximation(w)
    p.guide((w, -195), (w, a))
    p.guide((0.2, a), (w, a))
    p.curve(approximation, samples=1, knots=[1, 100], weight=3)
    p.curve(lambda v: -90 - math.degrees(math.atan2(v, 10)), color=INK, dashed=True, weight=1.6)
    for corner in (1, 100):
        p.mark(corner, approximation(corner), hollow=True)
    p.mark(w, a)
    d.text(p.x(w) - 14, p.y(a) + 18, f"−{-a:.1f}°", size=17, bold=True, color=NAVY, anchor="end")
    d.text(p.x(w) - 14, 265, f"ω = √10 ≈ {w:.2f} rad/s", size=16, color=NAVY, anchor="end")
    d.text(p.x(12), p.y(-110), "−45°/dec", size=17, color=BLUE, bold=True, anchor="start")
    return d


def resonance() -> Drawing:
    d = Drawing(760, 368, "Câu 86 — Biên độ tuyến tính và đỉnh cộng hưởng")
    p = Plot(d, 82, 62, 716, 292, (1, 40), (0, 1.6), log_x=True)
    p.axes([1, 2, 3, 4, 5, 7, 10, 15, 20, 30, 40], [i / 5 for i in range(9)],
           "|G(jω)|", xlabel="ω (rad/s)")

    def magnitude(w: float) -> float:
        return 100 / math.hypot(100 - w**2, 8 * w)

    wr, wn = math.sqrt(68), 10
    peak = magnitude(wr)
    p.guide((1, peak), (wr, peak))
    for w in (wr, wn):
        p.guide((w, 0), (w, magnitude(w)), color=BLUE if w == wr else SLATE)
    p.curve(magnitude, knots=[wr, wn])
    p.mark(wr, peak)
    p.mark(wn, magnitude(wn), hollow=True)
    d.text(p.x(wr) - 15, p.y(peak) - 17, f"M_{{r}} ≈ {peak:.3f}  ({db(peak):.2f} dB)",
           size=17, color=NAVY, bold=True, anchor="end")
    d.text(p.x(wr) - 15, 265, f"ω_{{r}} ≈ {wr:.2f} rad/s", anchor="end", size=17, color=BLUE)
    d.text(p.x(wn) + 18, p.y(magnitude(wn)) - 17, "ω_{n} = 10 rad/s", anchor="start", size=17, color=NAVY)
    d.text(p.x(wn) + 24, p.y(magnitude(wn)) + 10, f"|G| = {magnitude(wn):.2f}",
           anchor="start", size=17, color=NAVY, bold=True)
    return d


def wheatstone(*, ina: bool) -> Drawing:
    title = "Mẫu 10.1 — Cầu đo biến dạng và INA" if ina else "Câu 95 — Cầu Wheatstone cân bằng"
    d = Drawing(780 if ina else 720, 372, title)
    left, right = (159, 324) if ina else (209, 511)
    mid = (left + right) / 2
    d.supply(mid, 55, "V_{s} = 5 V" if ina else "V_{s}")
    d.line((mid, 55), (mid, 74))
    for y in (74, 310):
        d.line((left, y), (right, y))
        d.dot(mid, y)
    d.line((mid, 310), (mid, 333))
    d.ground(mid, 333)
    for x in (left, right):
        d.resistor((x, 74), (x, 192), length=38)
        d.resistor((x, 192), (x, 310), length=38, sensor=ina and x == right)
    d.text(left - 19, 133, "R_{1} = 120 Ω", anchor="end", size=17, color=NAVY)
    d.text(left - 19, 251, "R_{2} = 120 Ω" if ina else "R_{2} = 180 Ω", anchor="end", size=17, color=NAVY)
    d.text(right + 19, 133, "R_{3} = 120 Ω" if ina else "R_{3} = 200 Ω", anchor="start", size=17, color=NAVY)
    if ina:
        d.text(right + 34, 251, "R_{4} = R + ΔR", anchor="start", size=17, color=NAVY)
        d.text(right + 34, 278, "ΔR = 0.96 Ω", anchor="start", size=16, color=BLUE)
        d.text(42, 333, "R = 120 Ω", anchor="start", size=16, color=NAVY)
        # The left tap bridges over the right leg without a junction.
        d.line((left, 192), (247, 192), (247, 172), (right - 9, 172))
        bridge = f"M{right - 9} 172 C{right - 9} 159 {right + 9} 159 {right + 9} 172"
        d.path(bridge, color=WHITE, weight=7)
        d.path(bridge)
        d.line((right + 9, 172), (497, 172))
        d.line((right, 192), (415, 192), (415, 216), (497, 216))
        d.rect(497, 142, 156, 104, radius=4)
        d.text(514, 172, "−", size=20, bold=True)
        d.text(514, 216, "+", size=20, bold=True)
        d.text(582, 178, "INA", bold=True, size=20, color=NAVY)
        d.text(582, 211, "3 op-amp", size=17, color=NAVY)
        d.text(575, 281, "R_{INA} = 10 kΩ", size=17, color=NAVY)
        d.text(575, 312, "R_{g} = 1 kΩ", size=17, color=NAVY)
        d.line((653, 194), (742, 194))
        d.terminal(742, 194)
        d.signal(703, 173, "V_{out} = ?")
    else:
        d.text(right + 19, 251, "R_{4} = ?", anchor="start", size=18, color=BLUE, bold=True)
        d.line((left, 192), (mid - 24, 192))
        d.line((mid + 24, 192), (right, 192))
        d.circle(mid, 192, 24, weight=2.1)
        d.text(mid, 192, "V", size=20, bold=True, color=NAVY)
        d.text(mid, 144, "V_{b} = 0 V", size=18, bold=True, color=BLUE)
    for x in (left, right):
        d.dot(x, 192)
    return d


def rc_filter(*, adc: bool) -> Drawing:
    title = "Mẫu 10.2 — Lọc RC trước bộ lấy mẫu" if adc else "Câu 107 — DAC dùng PWM và mạch RC"
    d = Drawing(740, 252, title)
    d.rect(30, 42, 195, 123, radius=4)
    d.text(127, 66, "Tín hiệu cảm biến" if adc else "PWM   0–5 V", bold=True, color=NAVY, size=17)
    if adc:
        d.line(*[(66 + i, 102 - 15 * math.sin(i * math.pi / 30)) for i in range(121)],
               color=BLUE, weight=2.3)
        d.text(127, 140, "Nhiễu  f = 850 Hz", size=16)
    else:
        d.line((65, 115), (75, 115), (75, 90), (101, 90), (101, 115), (127, 115),
               (127, 90), (153, 90), (153, 115), (179, 115), (179, 90), (190, 90), color=BLUE, weight=2.3)
        d.text(127, 140, "f = 10 kHz,  D = 0.5", size=16)
    d.resistor((225, 102), (415, 102), length=58)
    d.text(320, 70, "R = 1 kΩ" if adc else "R = 10 kΩ", color=NAVY)
    d.capacitor(415, 102, 207)
    d.ground(415, 207)
    d.text(449, 155, "C = 1 μF" if adc else "C = 0.1 μF", anchor="start", color=NAVY)
    if adc:
        d.line((415, 102), (552, 102))
        d.rect(552, 59, 160, 86, radius=4)
        d.text(632, 86, "ADC", size=19, bold=True, color=NAVY)
        d.text(632, 118, "f_{s} = 1000 Hz", size=17, color=NAVY)
    else:
        d.line((415, 102), (665, 102))
        d.terminal(665, 102)
        d.signal(625, 79, "V_{out} = ?")
    d.dot(415, 102)
    return d


def pressure_loop() -> Drawing:
    d = Drawing(740, 290, "Câu 91 — Vòng dòng cảm biến áp suất và điện trở shunt")
    d.rect(29, 54, 198, 151, radius=4)
    d.text(128, 81, "Cảm biến áp suất", size=18, color=NAVY, bold=True)
    d.text(128, 114, "0–10 bar", color=NAVY, size=17)
    d.text(128, 148, "p = 6.25 bar", size=18, bold=True, color=BLUE)
    d.text(128, 181, "4–20 mA", color=NAVY, size=17)
    d.line((227, 81), (361, 81), (578, 81))
    d.line((258, 81), (328, 81), color=BLUE, weight=2.2, arrow=True)
    d.signal(293, 57, "I = ?")
    d.resistor((361, 81), (361, 218), length=52)
    d.text(339, 149, "R = 250 Ω", anchor="end", size=17, color=NAVY)
    d.line((128, 205), (128, 218), (578, 218))
    for y in (81, 218):
        d.dot(361, y)
    d.line((361, 218), (361, 250))
    d.ground(361, 250)
    d.rect(578, 52, 131, 195, radius=4)
    d.text(646, 149, "ADC", size=20, bold=True, color=NAVY)
    for y, sign in ((81, "+"), (218, "−")):
        d.text(598, y, sign, size=20, bold=True)
    d.text(446, 103, "+", color=BLUE, size=20, bold=True)
    d.text(446, 149, "V = ?", color=BLUE, size=19, bold=True)
    d.text(446, 195, "−", color=BLUE, size=20, bold=True)
    return d


def encoder() -> Drawing:
    d = Drawing(760, 346, "Câu 92 — Hai kênh encoder lệch pha và các cạnh đếm")
    for x, text in ((101, "PPR = 500"), (282, "Lấy mẫu T = 0.05 s"), (483, "ΔN = 250 xung"), (665, "Giải mã ×4")):
        d.text(x, 34, text, size=17, bold=True, color=NAVY)
    start, delta = 187, 134
    d.dimension((start, 85), (start + delta, 85))
    d.text(start + delta / 2, 66, "90°", size=16, color=NAVY)
    for i in range(4):
        x = start + delta * i
        d.line((x, 96), (x, 264), dashed=True, color=SLATE, weight=1.1)
    for i, lab in enumerate(("Kênh A", "Kênh B")):
        x, y = start + i * delta, 124 + 87 * i
        d.text(83, y + 22, lab, color=NAVY, size=18, bold=True)
        d.line((139, y + 44), (x, y + 44), (x, y), (x + 2 * delta, y),
               (x + 2 * delta, y + 44), (675, y + 44), color=BLUE, weight=2.6)
        for edge in (x, x + 2 * delta):
            d.line((edge - 31, y + 22), (edge - 5, y + 22), arrow=True)
    d.dimension((139, 286), (675, 286))
    d.text(407, 312, "Một chu kỳ tín hiệu", size=17, color=NAVY)
    return d


def amplifier_and_load() -> Drawing:
    d = panels("Câu 99 — Hai mạch độc lập", 415,
               ("(a) Khuếch đại không đảo", "(b) Cầu phân áp có tải"))
    d.text(201, 84, "GBW = 1 MHz,  G = 25", color=NAVY, size=17)
    d.opamp(175, 164, positive_top=True)
    d.line((63, 142), (175, 142))
    d.terminal(63, 142)
    d.signal(82, 120, "V_{in}")
    d.line((271, 164), (345, 164))
    d.terminal(345, 164)
    d.signal(326, 141, "V_{out}")
    d.line((175, 186), (115, 186), (115, 249))
    d.line((303, 164), (303, 249))
    d.resistor((115, 249), (303, 249))
    d.signal(209, 225, "R_{f} = ?")
    d.resistor((115, 249), (115, 352))
    d.text(137, 301, "R_{i} = 2 kΩ", anchor="start", size=17)
    d.ground(115, 352)
    d.dot(115, 249)
    d.dot(303, 164)
    d.supply(505, 106, "V_{s} = 10 V")
    d.resistor((505, 106), (505, 213))
    d.text(528, 157, "R_{1} = 10 kΩ", size=17, anchor="start")
    d.line((505, 213), (667, 213))
    d.signal(642, 190, "V_{tải} = ?")
    for x, label in ((505, "R_{2}"), (667, "R_{L}")):
        d.resistor((x, 213), (x, 335), length=48)
        d.text(x - 18, 260, label, size=17, anchor="end", color=NAVY)
        d.text(x - 18, 289, "10 kΩ", size=16, anchor="end")
    d.dot(505, 213)
    d.line((505, 335), (667, 335))
    d.dot(586, 335)
    d.line((586, 335), (586, 352))
    d.ground(586, 352)
    return d


def flyback(d: Drawing, load_x: int, diode_x: int, top: int, bottom: int) -> None:
    """Shunt an inductive load, cathode at the positive rail and anode at the switch."""
    mid = (top + bottom) / 2
    d.line((load_x, top), (diode_x, top), (diode_x, mid - 25))
    d.diode(diode_x, mid, cathode="top")
    d.line((diode_x, mid + 25), (diode_x, bottom), (load_x, bottom))
    d.dot(load_x, top)
    d.dot(load_x, bottom)
    for y, label in ((mid - 24, "K"), (mid + 24, "A")):
        d.text(diode_x + 22, y, label, size=15, color=NAVY, bold=True)


def motor_pwm() -> Drawing:
    d = Drawing(750, 431, "Mẫu 11.2 — Tầng công suất PWM cho động cơ DC")
    d.supply(366, 55, "+V_{s} = 24 V")
    d.line((366, 55), (366, 93))
    d.motor(366, 117)
    d.line((366, 141), (366, 159))
    d.coil(366, 187)
    d.line((366, 215), (366, 272))
    d.text(303, 116, "Động cơ DC", anchor="end", color=NAVY, size=17)
    d.text(303, 186, "L = 1.2 mH", anchor="end", color=NAVY, size=17)
    d.line((422, 111), (422, 197), arrow=True, color=BLUE, weight=2.1)
    d.signal(436, 153, "I = 5 A", anchor="start")
    flyback(d, 366, 548, 74, 235)
    d.text(592, 140, "Flyback", anchor="start", size=17, color=NAVY, bold=True)
    d.text(592, 170, "V_{F} = 0.8 V", anchor="start", size=17, color=NAVY)
    d.nmos(366, 316)
    d.line((366, 360), (366, 390))
    d.ground(366, 390)
    d.rect(35, 261, 191, 110, radius=4)
    d.text(130, 286, "PWM", size=18, bold=True, color=NAVY)
    d.line((67, 324), (77, 324), (77, 305), (97, 305), (97, 324), (127, 324),
           (127, 305), (147, 305), (147, 324), (177, 324), (177, 305), (194, 305), color=BLUE, weight=2.2)
    d.text(130, 349, "f = 20 kHz,  D = 0.4", size=16, color=NAVY)
    d.line((226, 316), (300, 316))
    d.text(427, 296, "N-MOSFET", anchor="start", size=18, color=NAVY, bold=True)
    d.text(427, 334, "R_{DS(on)} = 0.04 Ω", size=18, anchor="start", color=NAVY)
    return d


def servo_pulses() -> Drawing:
    d = Drawing(760, 358, "Câu 103 — Các xung điều khiển RC servo")
    d.dimension((198, 69), (684, 69))
    d.text(441, 36, "T = 20 ms  (50 Hz)", bold=True, size=18, color=NAVY)
    for x in (198, 684):
        d.line((x, 79), (x, 288), color=SLATE, dashed=True, weight=1.3)
    # The unknown width is deliberately schematic, not an interpolated measurement.
    rows = (("0°", "1.0 ms", 82), ("180°", "2.0 ms", 164), ("135°", "t = ?", 113))
    for i, (angle, duration, length) in enumerate(rows):
        y = 101 + 71 * i
        d.text(105, y + 17, angle, color=NAVY, size=19, bold=True)
        d.line((150, y + 34), (198, y + 34), (198, y), (198 + length, y),
               (198 + length, y + 34), (684, y + 34), (684, y), (715, y),
               color=BLUE if i < 2 else INK, dashed=i == 2, weight=2.6)
        d.text(198 + length + 18, y + 3, duration, color=NAVY, size=17, anchor="start", bold=True)
    d.text(380, 324, "Minh họa độ rộng xung, không theo tỉ lệ thời gian", color=SLATE, size=16)
    return d


def bjt_and_dac() -> Drawing:
    d = Drawing(780, 432, "Câu 110 — Tầng BJT và DAC R–2R độc lập")
    for x, width, label in ((22, 291, "(a) BJT NPN bão hòa"), (330, 428, "(b) DAC thang R–2R 3 bit")):
        d.rect(x, 22, width, 388, color=SLATE, fill=WHITE, radius=7, weight=1.3)
        d.text(x + width / 2, 47, label, size=18, bold=True, color=NAVY)
    d.supply(251, 106, "V_{cc}")
    d.line((251, 106), (251, 128))
    d.block(251, 148, 75, "Tải", height=40, size=17)
    d.line((251, 168), (251, 203))
    d.line((199, 125), (199, 177), arrow=True, color=BLUE)
    d.text(184, 149, "I_{C} = 1.0 A", anchor="end", size=16, color=BLUE)
    d.bjt(251, 247, "NPN")
    d.resistor((53, 247), (191, 247))
    d.terminal(53, 247)
    d.text(122, 217, "R_{B,max} = ?", size=17, color=BLUE)
    d.text(49, 276, "V_{pin} = 5.0 V", anchor="start", size=16, color=NAVY)
    d.line((251, 291), (251, 323))
    d.ground(251, 323)
    d.text(167, 374, "β_{f} = 50,  V_{BE} = 0.7 V", size=17, color=NAVY)

    d.text(447, 85, "0 = GND", color=NAVY, size=17)
    d.text(616, 85, "1 = V_{ref} = 8.0 V", color=NAVY, size=17)
    nodes = (432, 545, 658)
    d.line((364, 157), (nodes[0], 157))
    d.resistor((364, 157), (364, 253))
    d.text(383, 205, "2R", color=NAVY, size=16, anchor="start")
    d.ground(364, 253)
    for a, b in zip(nodes[:-1], nodes[1:], strict=True):
        d.resistor((a, 157), (b, 157), length=38)
        d.text((a + b) / 2, 130, "R", color=NAVY, size=17)
    d.line((nodes[-1], 157), (731, 157))
    d.terminal(731, 157)
    d.signal(704, 130, "V_{out} = ?")
    for i, (x, bit) in enumerate(zip(nodes, (1, 0, 1), strict=True)):
        d.dot(x, 157)
        d.resistor((x, 157), (x, 253))
        d.text(x + 19, 205, "2R", anchor="start", size=16, color=NAVY)
        d.line((x, 253), (x + (24 if bit else -24), 292), color=BLUE, weight=2.4)
        d.terminal(x, 253)
        for state in (0, 1):
            cx = x + (24 if state else -24)
            d.terminal(cx, 292)
            d.text(cx, 312, str(state), color=NAVY, size=15)
        d.text(x, 345, f"b_{{{i}}} = {bit}", color=NAVY, bold=True, size=17)
    d.text(nodes[0], 375, "LSB", size=15, color=SLATE)
    d.text(nodes[-1], 375, "MSB", size=15, color=SLATE)
    return d


def loop_panel(d: Drawing, kind: Literal["heater", "fridge", "voltage"]) -> None:
    """Four directional arrows and the two saturation branches at the correct levels."""
    shift = 377 if kind == "voltage" else 0
    origin, low, high = 93 + shift, 159 + shift, 285 + shift
    top, bottom = 134, 254
    voltage = kind == "voltage"
    if voltage:
        low_label, high_label = "V_{L} = −2 V", "V_{H} = +2 V"
    elif kind == "heater":
        low_label, high_label = "y_{L} = 95°C", "y_{H} = 105°C"
    else:
        low_label, high_label = "y_{L} = 3°C", "y_{H} = 5°C"
    axis = (low + high) / 2 if voltage else origin
    d.line((axis, 278), (axis, 91), arrow=True)
    d.text(axis, 76, "V_{out} (V)" if voltage else "u", size=16, color=NAVY, bold=True)
    baseline = (top + bottom) / 2 if voltage else bottom
    d.line((origin, baseline), (shift + 352, baseline), arrow=True)
    for y, label in ((top, "+12" if voltage else "1"), (bottom, "−12" if voltage else "0")):
        d.text(origin - 14, y, label, anchor="end", size=16, color=NAVY)
        d.line((origin, y), (shift + 327, y), color=SLATE, weight=1.1, dashed=True)
    for x, label in ((low, low_label), (high, high_label)):
        d.line((x, top), (x, 279), color=SLATE, weight=1.2, dashed=True)
        d.text(x, 296, label, size=16, color=NAVY)
    d.hysteresis(low, high, top, bottom, clockwise=kind != "fridge")
    d.text(shift + 350, baseline - 21, "V_{in}" if voltage else "y (°C)", size=15, anchor="end", color=NAVY)
    if voltage:
        d.text(axis - 13, baseline + 16, "0", size=15, color=NAVY)
        d.dimension((low, 333), (high, 333))
        d.text((low + high) / 2, 359, "ΔV = 4 V", size=17, color=NAVY, bold=True)
    else:
        on, off = ("y < 95°C", "y > 105°C") if kind == "heater" else ("y > 5°C", "y < 3°C")
        d.text(201, 339, f"{on}  ⇒  u = 1", size=17, color=NAVY)
        d.text(201, 370, f"{off}  ⇒  u = 0", size=17, color=NAVY)


def heater_cycle() -> Drawing:
    d = panels("Mẫu 12.1 — Vòng trễ và chu kỳ lò sưởi", 440, ("Lò sưởi", "Nhiệt độ và tín hiệu đóng cắt"))
    loop_panel(d, "heater")
    d.text(578, 83, "T_{a} = 25°C,  r = 100°C,  T_{∞} = 150°C", color=NAVY, size=16)
    start, stop = 484, 711
    # Normalize the two exponential legs to one cycle without labelling times.
    on, off = math.log(55 / 45), math.log(80 / 70)
    split = start + (stop - start) * on / (on + off)
    p = Plot(d, start, 130, stop, 209, (0, on + off), (95, 105))
    for y, value in ((130, "105"), (209, "95")):
        d.line((464, y), (728, y), dashed=True, color=SLATE, weight=1.3)
        d.text(454, y, value, anchor="end", size=15, color=NAVY)
    d.text(435, 107, "°C", size=15, color=NAVY)
    for x in (start, split, stop):
        d.line((x, 117), (x, 346), dashed=True, color=SLATE, weight=1.2)
    d.line((464, 112), (464, 224), (736, 224), arrow=True)
    d.text(733, 209, "t", size=16, color=NAVY)
    p.curve(lambda t: 150 - 55 * math.exp(-t) if t <= on else 25 + 80 * math.exp(on - t),
            knots=[on], samples=100)
    d.text(429, 240, "u(t)", size=16, bold=True, color=NAVY)
    d.line((464, 248), (464, 319), (736, 319), arrow=True)
    for y, value in ((266, "1"), (319, "0")):
        d.text(450, y, value, size=15, color=NAVY)
    d.text(733, 303, "t", size=16, color=NAVY)
    d.line((464, 319), (start, 319), (start, 266), (split, 266), (split, 319),
           (stop, 319), (stop, 266), (731, 266), color=BLUE, weight=2.6)
    for x1, x2, text in ((start, split, "t_{on} = ?"), (split, stop, "t_{off} = ?")):
        d.dimension((x1, 345), (x2, 345))
        d.text((x1 + x2) / 2, 363, text, size=16, color=NAVY)
    d.dimension((start, 384), (stop, 384))
    d.text((start + stop) / 2, 401, "T = ?", size=16, color=NAVY, bold=True)
    return d


def thermostat() -> Drawing:
    d = Drawing(780, 447, "Mẫu 12.2 — Mạch ổn nhiệt điều khiển relay")
    d.rect(28, 26, 387, 66, radius=4)
    d.text(221, 47, "r = 60°C,  W = 4°C", size=17, bold=True, color=NAVY)
    d.text(221, 72, "y_{L} = 58°C,  y_{H} = 62°C", size=16, color=NAVY)
    d.rect(28, 165, 156, 81, radius=4)
    d.text(106, 190, "Cảm biến", size=17, bold=True, color=NAVY)
    d.text(106, 220, "k_{s} = 10 mV/°C", size=16, color=NAVY)
    d.line((184, 206), (270, 206))
    d.opamp(270, 228)
    d.text(318, 153, "Nguồn 0–5 V", size=17, color=NAVY)
    d.line((270, 250), (225, 250), (225, 330))
    d.resistor((65, 330), (225, 330))
    d.terminal(65, 330)
    d.text(145, 302, "R_{1} = 10 kΩ", size=17, color=NAVY)
    d.signal(65, 363, "V_{ref} = ?")
    d.dot(225, 330)
    d.resistor((225, 330), (402, 330))
    d.signal(314, 302, "R_{2} = ?")
    d.line((402, 330), (402, 228), (366, 228))
    d.signal(399, 204, "V_{out}")
    d.resistor((402, 228), (552, 228))
    d.dot(402, 228)
    d.signal(477, 201, "R_{B} = ?")
    d.bjt(612, 228, "NPN")
    d.text(653, 231, "NPN", anchor="start", color=NAVY, size=17, bold=True)
    d.line((612, 272), (612, 321))
    d.ground(612, 321)
    d.supply(612, 55, "+V_{cc}")
    d.line((612, 55), (612, 93))
    d.coil(612, 121)
    d.line((612, 149), (612, 184))
    flyback(d, 612, 710, 73, 169)
    d.text(587, 105, "Relay", anchor="end", size=17, color=NAVY, bold=True)
    d.text(587, 136, "I_{C} = 40 mA", anchor="end", size=17, color=NAVY)
    d.text(611, 380, "β = 100,  V_{BE} = 0.7 V", size=17, color=NAVY)
    return d


def schmitt(item: Literal[111, 115, 118]) -> Drawing:
    title = f"Câu {item} — Mạch Schmitt trigger đảo"
    if item == 111:
        d = panels(title, 427, ("Schmitt trigger đảo", "Đặc tuyến chuyển mạch"))
        loop_panel(d, "voltage")
        d.text(201, 83, "±V_{sat} = ±12 V", size=17, color=NAVY)
        d.opamp(170, 164)
        d.line((58, 142), (170, 142))
        d.terminal(58, 142)
        d.signal(79, 120, "V_{in}")
        d.line((266, 164), (342, 164))
        d.terminal(342, 164)
        d.signal(322, 141, "V_{out}")
        d.line((170, 186), (109, 186), (109, 254))
        d.line((301, 164), (301, 254))
        d.dot(301, 164)
        d.resistor((109, 254), (301, 254))
        d.signal(205, 228, "R_{2} = ?")
        d.resistor((109, 254), (109, 356))
        d.dot(109, 254)
        d.text(133, 305, "R_{1} = 10 kΩ", anchor="start", size=17, color=NAVY)
        d.ground(109, 356)
        return d
    single = item == 115
    d = Drawing(720, 329, title)
    d.text(269, 39, "Nguồn đơn 0–5 V" if single else "±V_{sat} = ±12 V", size=18, bold=True, color=NAVY)
    d.opamp(234, 124)
    d.line((68, 102), (234, 102))
    d.terminal(68, 102)
    d.signal(92, 79, "V_{in}")
    d.line((330, 124), (449, 124))
    d.terminal(449, 124)
    d.signal(411, 99, "V_{out}")
    if single:
        d.text(410, 69, "0 V / 5 V", size=16, color=NAVY)
    d.line((234, 146), (198, 146), (198, 242))
    d.resistor((68, 242), (198, 242))
    d.terminal(68, 242)
    d.text(126, 211, "R_{1} = 10 kΩ", size=17, color=NAVY)
    d.signal(91, 281, "V_{ref} = ?" if single else "V_{ref} = 3 V")
    d.dot(198, 242)
    d.resistor((198, 242), (388, 242))
    d.line((388, 242), (388, 124))
    d.dot(388, 124)
    d.text(293, 211, "R_{2} = ?" if single else "R_{2} = 50 kΩ", size=17, color=BLUE if single else NAVY)
    d.rect(496, 85, 190, 158, radius=4)
    d.text(591, 119, "Ngưỡng yêu cầu" if single else "Ngưỡng chuyển", size=17, color=NAVY, bold=True)
    d.text(591, 163, "V_{H} = 3.0 V" if single else "V_{H} = ?", size=18, color=NAVY)
    d.text(591, 204, "V_{L} = 2.0 V" if single else "V_{L} = ?", size=18, color=NAVY)
    return d


def switching_cycle() -> Drawing:
    d = Drawing(760, 370, "Câu 113 — Chu kỳ nhiệt độ và hai lần chuyển trạng thái")
    start, peak, end = 140, 245, 665
    top, bottom = 99, 243
    d.line((80, 59), (80, 269), (728, 269), arrow=True)
    d.text(80, 35, "y (°C)", size=17, color=NAVY, bold=True)
    d.text(721, 249, "t", size=17, color=NAVY)
    for y, label in ((top, "y_{H}"), (bottom, "y_{L}")):
        d.line((80, y), (706, y), color=SLATE, weight=1.3, dashed=True)
        d.text(52, y, label, size=17, color=NAVY)
    d.dimension((104, top), (104, bottom))
    d.text(51, 171, "W = ?", size=16, color=NAVY)
    for x, y in ((start, bottom), (peak, top), (end, bottom)):
        d.line((x, y), (x, 302), color=SLATE, weight=1.3, dashed=True)
    # Equal changes in temperature, four times as long for the falling leg.
    d.line((start, bottom), (peak, top), (end, bottom), color=BLUE, weight=2.8)
    d.line((end, bottom), (707, bottom - 0.4 * (bottom - top)), color=BLUE, weight=2.2, dashed=True)
    d.text(186, 64, "ON   +a = 0.2°C/s", size=17, color=NAVY, bold=True)
    d.text(501, 64, "OFF   −b = −0.05°C/s", size=17, color=NAVY, bold=True)
    for x, y in ((start, bottom), (peak, top)):
        d.circle(x, y, 5, color=WHITE, fill=BLUE, weight=1.5)
    d.text(174, 221, "Bật", size=16, color=NAVY, anchor="start")
    d.text(263, 122, "Tắt", size=16, color=NAVY, anchor="start")
    d.dimension((start, 303), (end, 303))
    d.text((start + end) / 2, 336, "Một chu kỳ T gồm 1 lần bật và 1 lần tắt", size=17, color=NAVY, bold=True)
    return d


def actuation_delay() -> Drawing:
    d = Drawing(770, 416, "Câu 114 — Nhiệt độ khi có trễ tác động")
    left, peak, valley = 124, 356, 588
    top, high, low, bottom = 91, 132, 250, 291
    d.line((78, 71), (78, 360), (733, 360), arrow=True)
    d.text(78, 43, "y (°C)", bold=True, color=NAVY, size=17)
    d.text(729, 338, "t", size=17, color=NAVY)
    for y, label in ((high, "105"), (low, "95")):
        d.line((78, y), (716, y), dashed=True, color=SLATE, weight=1.4)
        d.text(63, y, label, anchor="end", color=NAVY, size=16)
    d.text(128, high - 20, "y_{H}", size=17, color=NAVY)
    d.text(128, low - 20, "y_{L}", size=17, color=NAVY)
    d.dimension((105, high), (105, low))
    d.text(121, 163, "W = 10°C", size=16, color=NAVY, anchor="start")
    # A qualitative symmetric overshoot. Solve the curve for both threshold crossings.
    curvature = 0.35
    change = -math.expm1(-curvature)

    def leg(f: float) -> float:
        return -math.expm1(-curvature * f) / change

    cross = -math.log1p(-change * (bottom - high) / (bottom - top)) / curvature
    span = peak - left
    for x, sign, y in ((left, -1, bottom), (peak, 1, top), (valley, -1, bottom)):
        count = 100 if x != valley else 52
        d.line(*[(x + span * i / 100, y + sign * (bottom - top) * leg(i / 100))
                 for i in range(count + 1)], color=BLUE, weight=2.7)
    for x, y, threshold, ydim, ytext in ((peak, top, high, 63, 36), (valley, bottom, low, 319, 341)):
        x0 = x - span * (1 - cross)
        d.line((x0, threshold), (x0, ydim), color=SLATE, weight=1.2, dashed=True)
        d.line((x, y), (x, ydim), color=SLATE, weight=1.2, dashed=True)
        d.dimension((x0, ydim), (x, ydim))
        d.text((x0 + x) / 2, ytext, "t_{d} = 10 s", size=16, color=NAVY)
        d.circle(x0, threshold, 4.5, weight=1.6, color=NAVY)
        d.circle(x, y, 5, weight=1.5, color=WHITE, fill=BLUE)
    for x, y, threshold, marker in ((peak, top, high, 466), (valley, bottom, low, 433)):
        d.line((x, y), (marker, y), dashed=True, color=SLATE, weight=1.3)
        d.dimension((marker, threshold), (marker, y), color=BLUE)
        d.text(marker + 16, (y + threshold) / 2, "ΔT = ?", color=BLUE, anchor="start", size=17, bold=True)
    d.text(368, 381, "Thời gian minh họa, không theo tỉ lệ", size=15, color=SLATE)
    return d


def fridge_samples() -> Drawing:
    d = panels("Câu 116 — Vòng trễ tủ lạnh và các mẫu nhiệt độ", 435,
               ("Máy nén tủ lạnh", "Nhiệt độ đo được"))
    loop_panel(d, "fridge")
    p = Plot(d, 450, 110, 735, 312, (0.5, 7.5), (2, 6))
    p.axes(range(1, 8), range(2, 7), "y (°C)", xlabel="Mẫu k")
    for value in (3, 5):
        p.guide((0.5, value), (7.5, value), color=NAVY)
    for i, temp in enumerate((4.2, 5.3, 4.5, 3.2, 2.8, 4.0, 5.1), 1):
        p.mark(i, temp)
        d.text(p.x(i), p.y(temp) + (20 if temp < 3 or temp == 4.5 else -19), f"{temp:.1f}",
               size=15, color=NAVY, bold=True)
    line_key(d, 459, 385, "Ngưỡng 3°C và 5°C", color=NAVY, dashed=True)
    return d


def water_tank() -> Drawing:
    d = Drawing(740, 445, "Câu 117 — Bồn nước, bơm cấp và tải xả liên tục")
    d.tank(146, 474, 111, 340, 165)
    d.line((44, 64), (115, 64))
    d.circle(140, 64, 25, weight=2.2)
    d.line((128, 48), (158, 64), (128, 80), (128, 48), color=NAVY, weight=2)
    d.line((165, 64), (246, 64), (246, 128), arrow=True, color=BLUE, weight=2.7)
    d.text(140, 109, "Bơm", size=17, color=NAVY, bold=True, anchor="end")
    d.text(278, 49, "Q_{in} = 0.01 m^{3}/s", size=18, color=NAVY, anchor="start", bold=True)
    d.text(278, 80, "Khi u = 1", size=16, color=NAVY, anchor="start")
    for y, label, action in ((140, "y_{H} = 1.6 m", "Tắt bơm"), (190, "y_{L} = 1.2 m", "Bật bơm")):
        d.line((146, y), (510, y), dashed=True, color=NAVY, weight=1.6)
        d.line((466, y), (482, y), color=NAVY, weight=3)
        d.text(523, y, label, anchor="start", size=17, color=NAVY, bold=True)
        d.text(628, y, action, anchor="start", size=16, color=NAVY)
    d.text(310, 267, "A = 0.5 m^{2}", size=20, color=NAVY, bold=True)
    d.line((310, 351), (310, 411), color=BLUE, weight=2.7, arrow=True)
    d.text(348, 374, "Q_{out} = 0.002 m^{3}/s", size=18, color=NAVY, anchor="start", bold=True)
    d.text(348, 405, "Xả liên tục", size=16, color=NAVY, anchor="start")
    return d


def line_robot() -> Drawing:
    d = Drawing(780, 445, "Câu 120 — Phát hiện vạch và điều khiển động cơ")
    for x, label in ((113, "LED hồng ngoại"), (359, "Cảm biến và so sánh"), (641, "Tầng lái PNP")):
        d.text(x, 36, label, size=18, color=NAVY, bold=True)
    d.line((29, 61), (751, 61), color=SLATE, weight=1.2)
    d.supply(62, 119, "+5 V")
    d.resistor((62, 119), (62, 228), length=48)
    d.signal(85, 174, "R_{LED} = ?", anchor="start")
    d.diode(62, 253, cathode="bottom", led=True)
    d.line((62, 278), (62, 335))
    d.ground(62, 335)
    d.text(115, 270, "IR", size=16, color=NAVY, bold=True, anchor="start")
    d.text(106, 376, "V_{F} = 1.4 V", size=16, color=NAVY)
    d.text(106, 404, "I_{F} = 20 mA", size=16, color=NAVY)
    d.rect(190, 121, 158, 113, radius=4)
    d.text(269, 148, "Cảm biến IR", size=17, color=NAVY, bold=True)
    d.text(269, 181, "V_{trắng} = 3.8 V", size=16, color=NAVY)
    d.text(269, 210, "V_{đen} = 0.6 V", size=16, color=NAVY)
    d.line((348, 181), (391, 181))
    d.opamp(391, 203, positive_top=True)
    d.line((391, 225), (368, 225), (368, 279), (291, 279))
    d.terminal(291, 279)
    d.signal(276, 279, "V_{th} = ?", anchor="end")
    d.resistor((487, 203), (613, 203))
    d.signal(549, 174, "R_{B} = ?")
    d.text(510, 237, "V_{OP}", size=16, color=NAVY)
    d.text(417, 324, "Mức thấp  V_{OP} = 0.3 V", size=17, color=NAVY)
    d.bjt(673, 203, "PNP")
    d.supply(673, 119, "V_{cc} = 5 V")
    d.line((673, 119), (673, 159))
    d.line((673, 247), (673, 270))
    d.motor(673, 294)
    d.line((673, 318), (673, 346))
    d.ground(673, 346)
    d.text(634, 292, "I_{C} = 200 mA", size=16, anchor="end", color=NAVY)
    d.text(615, 397, "β = 50,  V_{EB} = 0.7 V", size=17, color=NAVY)
    return d


def drawings() -> dict[str, Drawing]:
    return {
        "d01_m1_1": multi_loop(),
        "d01_m1_2": prefilter_loop(),
        "d01_m1_2_sol": prefilter_sfg(),
        "d01_c001": nested_negative(),
        "d01_c002": parallel_paths(),
        "d01_c003": move_summer(forward=True),
        "d01_c004": move_takeoff(forward=True),
        "d01_c005": loop_comparison(to_sfg=False),
        "d01_c006": loop_comparison(to_sfg=True),
        "d01_c007": move_summer(forward=False),
        "d01_c008": nested_mixed(),
        "d01_c009": move_takeoff(forward=False),
        "d01_c010": shared_summer(),
        "d04_m4_1": clamp_drill(),
        "d04_m4_2": sequential_loop(tank=False),
        "d04_c032": sequential_loop(tank=True),
        "d04_c034": masked_branches(selection=False),
        "d04_c035": interlock(),
        "d04_c037": masked_branches(selection=True),
        "d04_c040": traffic_lights(),
        "d02_m2_1_sol": first_order_step(),
        "d02_m2_2_sol": second_order_step(measured=False),
        "d02_c017": mass_spring_damper(),
        "d02_c019": second_order_step(measured=True),
        "d03_m3_2": reaction_curve(example=True),
        "d03_c027": reaction_curve(example=False),
        "d03_c029": discrete_pid(),
        "d06_c057": parallel_feedback(),
        "d06_c059": pole_zero_map(),
        "d07_c063": four_pole_sets(),
        "d08_m8_2": design_boundaries("Mẫu 8.2"),
        "d08_c071_sol": design_boundaries("Câu 71"),
        "d08_c077": design_boundaries("Câu 77"),
        "d08_c080": move_pole(),
        "d09_m9_1_sol": bode_slopes("Mẫu 9.1"),
        "d09_m9_2_sol": bode_pair("Mẫu 9.2"),
        "d09_c082_sol": bode_slopes("Câu 82"),
        "d09_c084_sol": bode_pair("Câu 84"),
        "d09_c085_sol": bode_phase(),
        "d09_c086_sol": resonance(),
        "d09_c088_sol": bode_slopes("Câu 88"),
        "d09_c089_sol": bode_pair("Câu 89"),
        "d10_m10_1": wheatstone(ina=True),
        "d10_m10_2": rc_filter(adc=True),
        "d10_c091": pressure_loop(),
        "d10_c092": encoder(),
        "d10_c095": wheatstone(ina=False),
        "d10_c099": amplifier_and_load(),
        "d11_m11_2": motor_pwm(),
        "d11_c103": servo_pulses(),
        "d11_c107": rc_filter(adc=False),
        "d11_c110": bjt_and_dac(),
        "d12_m12_1": heater_cycle(),
        "d12_m12_2": thermostat(),
        "d12_c111": schmitt(111),
        "d12_c113": switching_cycle(),
        "d12_c114": actuation_delay(),
        "d12_c115": schmitt(115),
        "d12_c116": fridge_samples(),
        "d12_c117": water_tank(),
        "d12_c118": schmitt(118),
        "d12_c120": line_robot(),
    }


def main() -> None:
    sources = {name: drawing.svg() for name, drawing in drawings().items()}
    for name, source in sources.items():
        if ET.fromstring(source).tag != "{http://www.w3.org/2000/svg}svg":
            raise ValueError(f"Expected SVG root for {name}")
    FIGURES.mkdir(exist_ok=True)
    for name, source in sources.items():
        path = FIGURES / f"{name}.svg"
        if not path.exists() or path.read_bytes() != source.encode("utf-8"):
            path.write_text(source, encoding="utf-8", newline="\n")
    print(f"Generated {len(sources)} SVG files in {FIGURES.name}/")


if __name__ == "__main__":
    main()
