"""SVG scenes for the Colour Studio.

Every paintable shape has class "p", a data-k key (shapes with the same key are
painted together) and a data-n display name. Shapes with class "fx" are light
and shadow overlays; they never take clicks.
"""

VB = '0 0 1200 780'


def P(k, n, d, fill, extra=''):
    return f'<path class="p" data-k="{k}" data-n="{n}" d="{d}" fill="{fill}"{extra}/>'


def R(k, n, x, y, w, h, fill, rx=0, extra=''):
    return f'<rect class="p" data-k="{k}" data-n="{n}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{extra}/>'


def E(k, n, cx, cy, rx, ry, fill):
    return f'<ellipse class="p" data-k="{k}" data-n="{n}" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"/>'


def fx(d, fill, op):
    return f'<path class="fx" d="{d}" fill="{fill}" opacity="{op}"/>'


def fxr(x, y, w, h, fill, op, rx=0):
    return f'<rect class="fx" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" opacity="{op}"/>'


DEFS = '''<defs>
<linearGradient id="g-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe0f5"/><stop offset="1" stop-color="#eaf5fb"/></linearGradient>
<radialGradient id="g-light" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></radialGradient>
<linearGradient id="g-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
<linearGradient id="g-shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
<radialGradient id="g-pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".28"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
</defs>'''


def shell(back, side, ceil, floor, planks=True):
    s = P('back', 'Back wall', 'M240 110H960V560H240Z', back)
    s += P('side', 'Side walls', 'M0 0L240 110V560L0 780Z', side) + P('side', 'Side walls', 'M1200 0L960 110V560L1200 780Z', side)
    s += P('ceiling', 'Ceiling', 'M0 0H1200L960 110H240Z', ceil)
    s += P('floor', 'Floor', 'M0 780L240 560H960L1200 780Z', floor)
    # light and shade
    s += fx('M0 0L240 110V560L0 780Z', '#000', .10) + fx('M1200 0L960 110V560L1200 780Z', '#000', .06)
    s += fx('M0 0H1200L960 110H240Z', '#fff', .18)
    s += fx('M0 780L240 560H960L1200 780Z', 'url(#g-floor)', 1)
    s += '<path class="fx" d="M240 110H960V560H240Z" fill="url(#g-light)"/>'
    # skirting and corners
    s += fxr(240, 548, 720, 12, '#fff', .55) + fx('M0 768L240 552V560L0 780Z', '#fff', .45) + fx('M1200 768L960 552V560L1200 780Z', '#fff', .4)
    s += '<path class="fx" d="M240 110V560M960 110V560" stroke="#000" stroke-opacity=".08" stroke-width="2" fill="none"/>'
    if planks:
        lines = ''
        for i in range(1, 12):
            xb = 240 + i * 60
            xf = (xb - 600) * (780 - 335) / (560 - 335) + 600
            lines += f'M{xb} 560L{xf:.0f} 780'
        s += f'<path class="fx" d="{lines}" stroke="#000" stroke-opacity=".07" stroke-width="2" fill="none"/>'
    return s


def window_back(x, y, w, h, trim='#ffffff'):
    s = R('trim', 'Window frame', x, y, w, h, trim, 4)
    s += f'<rect class="fx" x="{x + 12}" y="{y + 12}" width="{w - 24}" height="{h - 24}" fill="url(#g-sky)" opacity="1"/>'
    s += f'<path class="fx" d="M{x + w / 2} {y + 12}V{y + h - 12}M{x + 12} {y + h * .45}H{x + w - 12}" stroke="{trim}" stroke-width="8"/>'
    s += f'<path class="fx" d="M{x + 30} {y + h - 20}L{x + w * .55} {y + 20}" stroke="#fff" stroke-opacity=".35" stroke-width="14"/>'
    s += fxr(x - 10, y + h, w + 20, 12, trim, 1, 3)
    return s


def plant(x, y, pot='#c8643b'):
    s = ''
    for dx, dy, rx, ry, rot in [(-30, -60, 18, 46, -30), (25, -70, 18, 50, 25), (0, -95, 16, 50, 0), (-50, -30, 14, 36, -55), (45, -35, 14, 36, 55)]:
        s += f'<ellipse class="fx" cx="{x + dx}" cy="{y + dy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {x + dx} {y + dy})" fill="#4f7a3f" opacity="1"/>'
    s += P('pot', 'Plant pot', f'M{x - 40} {y}H{x + 40}L{x + 30} {y + 80}H{x - 30}Z', pot)
    s += fx(f'M{x + 5} {y}H{x + 40}L{x + 30} {y + 80}H{x + 5}Z', '#000', .12)
    return s


def living():
    s = DEFS + shell('#e9ddd0', '#d9cbbb', '#f7f3ee', '#c8a27a')
    s += window_back(290, 160, 230, 260)
    s += R('art', 'Wall art', 640, 180, 230, 150, '#c8643b', 6, ' stroke="#3a2a1c" stroke-width="8"')
    s += fx('M652 300C700 250 740 290 780 250S850 270 858 260V318H652Z', '#fff', .25)
    s += E('rug', 'Rug', 640, 690, 360, 62, '#efe2cf')
    s += fx('M300 700 Q640 760 980 700', 'none', 0)
    s += '<ellipse class="fx" cx="720" cy="600" rx="300" ry="30" fill="url(#g-pool)"/>'
    # sofa
    s += R('sofa', 'Sofa', 520, 400, 400, 120, '#5d7f99', 22)
    s += R('sofa', 'Sofa', 500, 488, 440, 92, '#5d7f99', 16)
    s += R('sofa', 'Sofa', 480, 452, 56, 146, '#5d7f99', 18) + R('sofa', 'Sofa', 904, 452, 56, 146, '#5d7f99', 18)
    s += fxr(500, 540, 440, 40, '#000', .18, 12) + fxr(520, 400, 400, 30, '#fff', .12, 18)
    s += '<path class="fx" d="M720 490V540" stroke="#000" stroke-opacity=".15" stroke-width="3"/>'
    s += fxr(500, 596, 14, 18, '#3a2a1c', 1) + fxr(926, 596, 14, 18, '#3a2a1c', 1)
    s += R('cushion', 'Cushions', 552, 420, 96, 78, '#e9a23b', 16, ' transform="rotate(-6 600 459)"') + R('cushion', 'Cushions', 792, 420, 96, 78, '#e9a23b', 16, ' transform="rotate(6 840 459)"')
    # coffee table
    s += fxr(530, 648, 10, 50, '#3a2a1c', 1) + fxr(760, 648, 10, 50, '#3a2a1c', 1)
    s += R('table', 'Coffee table', 500, 628, 300, 26, '#8a5a3b', 10) + fxr(500, 644, 300, 10, '#000', .2, 6)
    s += '<circle class="fx" cx="590" cy="624" r="14" fill="#fff" opacity=".9"/>'
    # floor lamp
    s += '<path class="fx" d="M395 380V640M365 640H425" stroke="#2d2620" stroke-width="7" stroke-linecap="round"/>'
    s += P('lamp', 'Lamp shade', 'M355 320H435L455 385H335Z', '#f3dfb3') + fx('M335 385H455L452 375H338Z', '#000', .12)
    s += '<ellipse class="fx" cx="395" cy="300" rx="140" ry="120" fill="#ffd98a" opacity=".12"/>'
    s += plant(1040, 600)
    return s


def dining():
    s = DEFS + shell('#e6e2d6', '#d4cfc2', '#f7f5f0', '#b98a5e')
    s += window_back(280, 160, 220, 260)
    s += R('art', 'Wall art', 770, 200, 160, 190, '#2f7f86', 6, ' stroke="#3a2a1c" stroke-width="8"')
    s += '<circle class="fx" cx="850" cy="270" r="40" fill="#fff" opacity=".25"/>'
    s += R('sideboard', 'Sideboard', 750, 430, 190, 130, '#8a5a3b', 6) + '<path class="fx" d="M813 440V550M877 440V550" stroke="#000" stroke-opacity=".2" stroke-width="3"/>' + fxr(750, 430, 190, 10, '#fff', .15)
    s += P('rug', 'Rug', 'M300 640H960L1060 770H200Z', '#d8c3a5')
    s += '<path class="fx" d="M720 0V230" stroke="#2d2620" stroke-width="3"/>'
    s += P('pendant', 'Pendant light', 'M670 230H770L800 285H640Z', '#2d2620') + '<ellipse class="fx" cx="720" cy="300" rx="180" ry="80" fill="#ffd98a" opacity=".14"/>'
    # back chairs
    for x in (470, 720):
        s += R('chairs', 'Chairs', x, 430, 100, 110, '#c49a6c', 14) + fxr(x, 430, 100, 20, '#fff', .15, 12)
    # table
    s += P('table', 'Dining table', 'M420 520H900L950 580H370Z', '#6b4a35')
    s += R('table', 'Dining table', 370, 580, 580, 20, '#6b4a35', 4) + fxr(370, 580, 580, 20, '#000', .25, 4)
    s += fxr(392, 600, 16, 120, '#3a2a1c', 1) + fxr(912, 600, 16, 120, '#3a2a1c', 1)
    s += P('runner', 'Table runner', 'M610 522H710L730 578H590Z', '#e9a23b')
    s += P('vase', 'Vase', 'M648 470C640 500 640 520 652 528H676C688 520 688 500 680 470Z', '#2f4fa0')
    s += '<path class="fx" d="M664 470C650 440 640 430 630 420M664 470C670 440 690 430 700 425M664 470V430" stroke="#4f7a3f" stroke-width="4" fill="none"/>'
    # front chairs
    for x in (430, 780):
        s += R('chairs', 'Chairs', x, 600, 120, 150, '#c49a6c', 16) + fxr(x, 690, 120, 60, '#000', .15, 12)
    return s


def kitchen():
    s = DEFS + shell('#eef0ea', '#dfe2da', '#f7f7f4', '#d6c7b4')
    s += R('upper', 'Upper cabinets', 260, 140, 320, 150, '#2f4a4f', 6) + '<path class="fx" d="M340 150V280M420 150V280M500 150V280" stroke="#000" stroke-opacity=".25" stroke-width="3"/>'
    s += window_back(600, 160, 170, 150)
    s += R('splash', 'Backsplash tiles', 260, 310, 520, 130, '#f4f1ea', 0)
    tiles = ''.join(f'M260 {y}H780' for y in range(336, 440, 26)) + ''.join(f'M{x} 310V440' for x in range(312, 780, 52))
    s += f'<path class="fx" d="{tiles}" stroke="#000" stroke-opacity=".1" stroke-width="2"/>'
    s += R('fridge', 'Refrigerator', 795, 210, 155, 350, '#cfd3d6', 10) + '<path class="fx" d="M795 330H950M815 250V310M815 350V420" stroke="#000" stroke-opacity=".25" stroke-width="4" stroke-linecap="round"/>' + fxr(930, 210, 20, 350, '#000', .08)
    s += R('lower', 'Lower cabinets', 260, 462, 520, 98, '#2f4a4f', 4) + '<path class="fx" d="M390 470V552M520 470V552M650 470V552M372 500H382M400 500H410M632 500H642M660 500H670" stroke="#000" stroke-opacity=".3" stroke-width="3"/>'
    s += R('counter', 'Countertop', 250, 440, 540, 24, '#e9e4dc', 4) + fxr(250, 456, 540, 8, '#000', .15)
    s += '<path class="fx" d="M330 440V420H380V440M460 434H540" stroke="#555" stroke-width="5" fill="none"/>'
    # island
    s += P('counter', 'Countertop', 'M380 590H900L920 620H360Z', '#e9e4dc')
    s += R('island', 'Kitchen island', 380, 620, 520, 120, '#c49a6c', 4) + fxr(380, 620, 520, 10, '#000', .2) + '<path class="fx" d="M510 630V730M640 630V730M770 630V730" stroke="#000" stroke-opacity=".18" stroke-width="3"/>'
    for x in (300, 960):
        s += '<path class="fx" d="M%d 640V760M%d 640V760" stroke="#2d2620" stroke-width="5"/>' % (x + 10, x + 50)
        s += R('stools', 'Bar stools', x, 620, 70, 24, '#e9a23b', 10)
    for x in (330, 470, 610):
        s += f'<path class="fx" d="M{x} 0V60" stroke="#2d2620" stroke-width="3"/>'
        s += P('pendant', 'Pendant lights', f'M{x - 26} 60H{x + 26}L{x + 34} 92H{x - 34}Z', '#e9a23b')
    s += plant(1080, 640, '#e9e4dc')
    return s


def bedroom():
    s = DEFS + shell('#e3d6c8', '#d3c4b4', '#f7f2ec', '#a87e5a')
    # left wall window with curtains
    s += P('trim', 'Window frame', 'M60 190L190 245V450L60 500Z', '#ffffff') + fx('M72 205L178 250V440L72 485Z', 'url(#g-sky)', 1)
    s += P('curtains', 'Curtains', 'M30 150L80 172V560L30 590Z', '#8fb8c9') + P('curtains', 'Curtains', 'M175 214L215 230V520L175 540Z', '#8fb8c9')
    s += fx('M30 150L80 172V560L30 590Z', '#000', .12)
    s += R('art', 'Wall art', 520, 160, 220, 110, '#d4a537', 6, ' stroke="#3a2a1c" stroke-width="8"')
    s += R('headboard', 'Headboard', 420, 290, 420, 210, '#5c3d2e', 24) + '<path class="fx" d="M490 300V490M560 300V490M630 300V490M700 300V490M770 300V490" stroke="#000" stroke-opacity=".12" stroke-width="3"/>'
    s += '<ellipse class="fx" cx="630" cy="660" rx="360" ry="40" fill="url(#g-pool)"/>'
    s += P('sheet', 'Bed sheet', 'M400 470H860L930 640H330Z', '#f5efe6')
    s += R('pillows', 'Pillows', 455, 420, 160, 72, '#cde0e8', 26) + R('pillows', 'Pillows', 645, 420, 160, 72, '#cde0e8', 26)
    s += P('blanket', 'Blanket', 'M372 560H888L935 650H325Z', '#2f4fa0') + R('blanket', 'Blanket', 325, 650, 610, 44, '#2f4fa0', 6) + fxr(325, 650, 610, 44, '#000', .22, 6)
    s += fx('M372 560H888L895 575H366Z', '#fff', .2)
    for x in (300, 870):
        s += R('sidetable', 'Side tables', x, 450, 95, 110, '#8a5a3b', 6) + fxr(x, 495, 95, 4, '#000', .25)
        s += f'<path class="fx" d="M{x + 47} 400V450" stroke="#2d2620" stroke-width="5"/>'
        s += P('lamp', 'Lamp shades', f'M{x + 22} 360H{x + 72}L{x + 84} 405H{x + 10}Z', '#f3dfb3')
        s += f'<ellipse class="fx" cx="{x + 47}" cy="380" rx="90" ry="80" fill="#ffd98a" opacity=".12"/>'
    s += P('rug', 'Rug', 'M240 700H1020L1080 780H180Z', '#d8c3a5')
    return s


def kids():
    s = DEFS + shell('#f3ead7', '#e7dcc4', '#fbf8f1', '#c9ab84')
    s += R('stripe', 'Accent stripe', 240, 330, 720, 60, '#8fb8c9', 0)
    s += window_back(300, 150, 180, 150)
    for cx, cy, r in [(620, 190, 26), (700, 240, 18), (780, 180, 22), (860, 250, 16), (560, 260, 14)]:
        pts = []
        import math
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * .45
            pts.append(f'{cx + rr * math.cos(a):.1f} {cy + rr * math.sin(a):.1f}')
        s += P('stars', 'Wall stars', 'M' + 'L'.join(pts) + 'Z', '#e9a23b')
    s += R('shelf', 'Bookshelf', 770, 290, 160, 270, '#ffffff', 6) + '<path class="fx" d="M770 380H930M770 470H930" stroke="#000" stroke-opacity=".2" stroke-width="5"/>'
    books = ''
    for i, (x, h, c) in enumerate([(785, 70, '#c8643b'), (805, 60, '#2f4fa0'), (822, 74, '#4f7a3f'), (842, 56, '#e9a23b'), (790, 66, '#2f7f86'), (812, 72, '#d98a8f'), (834, 60, '#6e3b5c')]):
        y = 378 if i < 4 else 468
        books += f'<rect class="fx" x="{x}" y="{y - h}" width="16" height="{h}" fill="{c}" opacity="1"/>'
    s += books
    s += E('rug', 'Round rug', 620, 690, 300, 60, '#d98a8f')
    s += R('bedframe', 'Bed frame', 290, 470, 350, 130, '#2f7f86', 14) + fxr(290, 560, 350, 40, '#000', .18, 10)
    s += R('mattress', 'Mattress', 300, 440, 330, 46, '#ffffff', 12)
    s += R('blanket', 'Blanket', 380, 450, 250, 70, '#e9a23b', 10) + fxr(380, 500, 250, 20, '#000', .15, 8)
    s += R('pillows', 'Pillow', 310, 420, 90, 40, '#cde6d3', 16)
    s += R('toybox', 'Toy box', 690, 610, 160, 92, '#c8643b', 10) + fxr(690, 610, 160, 18, '#fff', .2, 8) + '<circle class="fx" cx="770" cy="660" r="12" fill="#fff" opacity=".6"/>'
    return s


def guest():
    s = DEFS + shell('#e8e3da', '#d8d1c5', '#f7f5f1', '#b58f6a')
    s += window_back(480, 150, 240, 250)
    s += P('curtains', 'Curtains', 'M420 120H500L510 480H410Z', '#a8b89a') + P('curtains', 'Curtains', 'M700 120H780L790 480H690Z', '#a8b89a')
    s += '<path class="fx" d="M400 120H800" stroke="#2d2620" stroke-width="6" stroke-linecap="round"/>' + fx('M420 120H500L510 480H410Z', '#000', .1)
    s += R('headboard', 'Headboard', 790, 330, 170, 170, '#8c7b6b', 18)
    s += P('comforter', 'Comforter', 'M770 470H960L1100 690H700Z', '#efe9e0') + fx('M700 640H1100V690H700Z', '#000', .1)
    s += R('pillows', 'Pillows', 800, 432, 130, 56, '#c9c2de', 22)
    s += P('throw', 'Bed throw', 'M735 590H1060L1085 650H715Z', '#6e3b5c')
    s += R('sidetable', 'Side table', 680, 470, 80, 95, '#5c3d2e', 6)
    s += P('lamp', 'Lamp shade', 'M692 395H748L758 440H682Z', '#f3dfb3') + '<path class="fx" d="M720 440V470" stroke="#2d2620" stroke-width="5"/>'
    # armchair
    s += R('armchair', 'Armchair', 290, 470, 200, 150, '#2e7d5b', 30) + R('armchair', 'Armchair', 270, 540, 240, 110, '#2e7d5b', 24) + fxr(270, 600, 240, 50, '#000', .2, 18)
    s += fxr(290, 650, 14, 26, '#2d2620', 1) + fxr(476, 650, 14, 26, '#2d2620', 1)
    s += plant(560, 640, '#e9e4dc')
    s += P('rug', 'Rug', 'M240 690H960L1040 780H160Z', '#d8c3a5')
    return s


ROOMS = [
    ('living', 'Living room', 'लिव्हिंग रूम', living),
    ('dining', 'Dining room', 'डायनिंग रूम', dining),
    ('kitchen', 'Kitchen', 'किचन', kitchen),
    ('bedroom', 'Master bedroom', 'मास्टर बेडरूम', bedroom),
    ('kids', 'Kids bedroom', 'मुलांची खोली', kids),
    ('guest', 'Guest bedroom', 'गेस्ट बेडरूम', guest),
]
