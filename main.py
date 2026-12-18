import struct, zlib, math, os

W, H = 1024, 1024
img = bytearray([0xFF, 0xFA, 0xF0] * W * H)

def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        img[i:i+3] = c

def line(x0, y0, x1, y1, c, thick=1):
    dx, dy = x1 - x0, y1 - y0
    steps = max(abs(dx), abs(dy), 1)
    for s in range(steps + 1):
        x = int(x0 + dx * s / steps)
        y = int(y0 + dy * s / steps)
        for tx in range(-thick//2, thick//2 + 1):
            for ty in range(-thick//2, thick//2 + 1):
                px(x + tx, y + ty, c)

def circle(cx, cy, r, c, fill=True):
    for dy in range(-r, r + 1):
        dx = int(math.sqrt(max(0, r*r - dy*dy)))
        y = cy + dy
        if fill:
            for x in range(cx - dx, cx + dx + 1):
                px(x, y, c)
        else:
            px(cx - dx, y, c)
            px(cx + dx, y, c)

def ellipse(cx, cy, rx, ry, c, fill=True):
    for dy in range(-ry, ry + 1):
        dx = int(rx * math.sqrt(max(0, 1 - dy*dy/(ry*ry))))
        y = cy + dy
        if fill:
            for x in range(cx - dx, cx + dx + 1):
                px(x, y, c)
        else:
            px(cx - dx, y, c)
            px(cx + dx, y, c)

def poly(pts, c):
    if not pts: return
    miny = max(0, min(p[1] for p in pts))
    maxy = min(H-1, max(p[1] for p in pts))
    for y in range(miny, maxy + 1):
        xs = []
        for i in range(len(pts)):
            x1, y1 = pts[i]
            x2, y2 = pts[(i+1)%len(pts)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                t = (y - y1) / (y2 - y1)
                xs.append(int(x1 + (x2 - x1) * t))
        xs.sort()
        for i in range(0, len(xs), 2):
            if i+1 < len(xs):
                for x in range(max(0, xs[i]), min(W, xs[i+1]) + 1):
                    px(x, y, c)

def thick_line(x0, y0, x1, y1, c, thick):
    line(x0, y0, x1, y1, c, thick)

def stamp_along(x0, y0, x1, y1, r, c, step=None):
    if step is None: step = r
    dx, dy = x1 - x0, y1 - y0
    dist = math.hypot(dx, dy)
    if dist == 0: return
    n = max(1, int(dist / step))
    for i in range(n + 1):
        t = i / n
        circle(int(x0 + dx * t), int(y0 + dy * t), r, c)

def outline_shape(draw_func, *args, outline_c=(40,30,20), fill_c=None, pad=2):
    if fill_c is None: fill_c = args[-1] if isinstance(args[-1], tuple) else (0,0,0)
    draw_func(*args[:-1], outline_c) if len(args) > 1 and callable(args[0]) else None

def arc_thick(cx, cy, r, a0, a1, c, thick=4):
    for a in range(int(a0*100), int(a1*100)):
        rad = a / 100.0
        x = int(cx + r * math.cos(rad))
        y = int(cy + r * math.sin(rad))
        for tx in range(-thick//2, thick//2 + 1):
            for ty in range(-thick//2, thick//2 + 1):
                px(x + tx, y + ty, c)

DARK = (40, 30, 20)
ORANGE = (230, 140, 40)
DARK_ORANGE = (190, 100, 20)
CREAM = (255, 245, 220)
PINK = (255, 180, 180)
DARK_BROWN = (80, 50, 20)
RED = (200, 40, 40)
GOLD = (210, 170, 30)
GREY = (120, 110, 100)
BLUE = (60, 120, 200)
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)

# Pale background
for y in range(H):
    for x in range(W):
        i = (y * W + x) * 3
        img[i:i+3] = (250, 248, 240)

# Floor shadow (ellipse under both subjects)
ellipse(512, 980, 480, 60, (200, 195, 185))

# ====== CAT (right side) ======
# Body ellipse
ellipse(665, 645, 297, 237, DARK)
ellipse(665, 645, 295, 235, ORANGE)

# Belly cream ellipse
ellipse(640, 680, 167, 122, DARK)
ellipse(640, 680, 165, 120, CREAM)

# Head circle
circle(685, 395, 150, DARK)
circle(685, 395, 148, ORANGE)

# Ears: wide filled orange triangles (base ~110px on head top, tips up) with pink inner
# Left ear
poly([(600, 300), (655, 215), (710, 300)], DARK)
poly([(605, 300), (655, 220), (705, 300)], ORANGE)
poly([(620, 290), (655, 230), (690, 290)], PINK)
# Right ear
poly([(660, 300), (715, 215), (770, 300)], DARK)
poly([(665, 300), (715, 220), (765, 300)], ORANGE)
poly([(680, 290), (715, 230), (750, 290)], PINK)

# Closed happy eyes: thick dark downward arcs
arc_thick(620, 380, 22, math.pi, 2*math.pi, DARK, 5)
arc_thick(750, 380, 22, math.pi, 2*math.pi, DARK, 5)

# Nose: pink triangle
poly([(685, 430), (675, 445), (695, 445)], DARK)
poly([(685, 432), (677, 443), (693, 443)], PINK)

# Mouth: tiny w
thick_line(685, 445, 670, 455, DARK, 2)
thick_line(670, 455, 685, 448, DARK, 2)
thick_line(685, 448, 700, 455, DARK, 2)
thick_line(700, 455, 685, 445, DARK, 2)

# Whiskers: 3 thick dark-brown lines each cheek on orange
for i, y in enumerate([410, 425, 440]):
    thick_line(540, y, 610, y, DARK_BROWN, 3)
    thick_line(760, y, 830, y, DARK_BROWN, 3)

# Front paw on belly with toe lines
ellipse(665, 760, 62, 42, DARK)
ellipse(665, 760, 60, 40, ORANGE)
thick_line(635, 760, 635, 785, DARK, 3)
thick_line(665, 760, 665, 785, DARK, 3)
thick_line(695, 760, 695, 785, DARK, 3)

# Stripes on back: 5 short thick darker-orange lines
for i, (x, y) in enumerate([(520, 520), (500, 570), (490, 620), (485, 670), (490, 710)]):
    angle = -0.3 + i * 0.05
    l = 45
    thick_line(x, y, int(x + l * math.cos(angle)), int(y + l * math.sin(angle)), DARK_ORANGE, 6)

# Forehead stripes: 3 short thick lines
for i, (x, y) in enumerate([(650, 290), (685, 280), (720, 290)]):
    thick_line(x, y, x + 35, y - 10, DARK_ORANGE, 5)

# Tail: ONE thick curved band from (430,790) to (820,855)
# Stamp dark circles r36 then orange r27 along same path
# Path: quadratic curve
def tail_path(t):
    x0, y0 = 430, 790
    x1, y1 = 625, 740
    x2, y2 = 820, 855
    u = 1 - t
    x = u*u*x0 + 2*u*t*x1 + t*t*x2
    y = u*u*y0 + 2*u*t*y1 + t*t*y2
    return x, y

for i in range(41):
    t = i / 40
    x, y = tail_path(t)
    circle(int(x), int(y), 36, DARK)
for i in range(41):
    t = i / 40
    x, y = tail_path(t)
    circle(int(x), int(y), 27, ORANGE)
# 2 stripe marks across tail (short thick lines perpendicular)
for t in [0.3, 0.7]:
    x, y = tail_path(t)
    angle = math.atan2(855-740, 820-625) + math.pi/2
    l = 55
    thick_line(int(x - l/2*math.cos(angle)), int(y - l/2*math.sin(angle)),
               int(x + l/2*math.cos(angle)), int(y + l/2*math.sin(angle)), DARK_ORANGE, 5)

# Sleep bubbles: 3 circles above cat head x<=930
for i, (bx, by) in enumerate([(820, 220), (870, 180), (920, 150)]):
    circle(bx, by, 18 - i*3, DARK)
    circle(bx, by, 16 - i*3, WHITE)
    circle(bx, by, 10 - i*2, (230, 240, 255))

# ====== CLOCK (left side) ======
# Will be continued in part 2# Clock body: red rim
circle(262, 605, 160, DARK)
circle(262, 605, 158, RED)
# Cream face
circle(262, 605, 132, DARK)
circle(262, 605, 130, CREAM)

# Bells: GOLD half-ellipses (flat side down-ish, tilted) attached at rim top-left/top-right
# Left bell center (165,465) rx52 ry42
ellipse(165, 465, 54, 44, DARK)
ellipse(165, 465, 52, 42, GOLD)
# Right bell center (360,465) rx52 ry42
ellipse(360, 465, 54, 44, DARK)
ellipse(360, 465, 52, 42, GOLD)
# Hammer knob between bells
circle(262, 465, 14, DARK)
circle(262, 465, 12, GREY)
circle(262, 465, 8, (180, 170, 150))

# Clock legs: thick lines to feet ellipses y~800
thick_line(200, 720, 180, 800, DARK, 8)
thick_line(325, 720, 345, 800, DARK, 8)
ellipse(180, 805, 27, 17, DARK)
ellipse(180, 805, 25, 15, GREY)
ellipse(345, 805, 27, 17, DARK)
ellipse(345, 805, 25, 15, GREY)

# Clock arms: thick lines from rim right side pushing into cat body at (445,590)/(445,665) with hand circles
# Upper arm
thick_line(380, 570, 445, 590, DARK, 10)
circle(445, 590, 22, DARK)
circle(445, 590, 20, CREAM)
# Lower arm
thick_line(380, 640, 445, 665, DARK, 10)
circle(445, 665, 22, DARK)
circle(445, 665, 20, CREAM)

# Clock face: angry brows, eyes dots, open shouting mouth oval (below center)
# Angry brows
thick_line(200, 550, 240, 530, DARK, 5)
thick_line(285, 530, 325, 550, DARK, 5)
# Eyes: dots
circle(220, 570, 8, DARK)
circle(305, 570, 8, DARK)
# Open shouting mouth oval (below center, not centered like nose)
ellipse(262, 635, 35, 25, DARK)
ellipse(262, 635, 33, 23, (100, 20, 20))

# Clock hands: visible hour/minute hands
# Hour hand (shorter, thick)
thick_line(262, 605, 262, 530, DARK, 6)
# Minute hand (longer, thinner)
thick_line(262, 605, 340, 605, DARK, 4)

# Motion arcs: 3 short thick dark arc lines near each bell
for cx, cy in [(165, 465), (360, 465)]:
    for j in range(3):
        r = 70 + j * 12
        a0 = -0.6 + j * 0.1
        a1 = -1.0 + j * 0.1
        arc_thick(cx, cy, r, a0, a1, DARK, 4)

# Sweat drops: 3 blue teardrops
for i, (sx, sy) in enumerate([(300, 500), (330, 480), (350, 520)]):
    poly([(sx, sy), (sx-6, sy-18), (sx+6, sy-18)], DARK)
    poly([(sx, sy+1), (sx-5, sy-16), (sx+5, sy-16)], BLUE)

# Write PNG
out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, 'entry.png')

# PNG encoder
def png_write(path, w, h, data):
    def chunk(tag, payload):
        return struct.pack('>I', len(payload)) + tag + payload + struct.pack('>I', zlib.crc32(tag + payload) & 0xFFFFFFFF)
    ihdr = struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        raw.extend(data[y*w*3:(y+1)*w*3])
    idat = zlib.compress(raw, 9)
    with open(path, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n')
        f.write(chunk(b'IHDR', ihdr))
        f.write(chunk(b'IDAT', idat))
        f.write(chunk(b'IEND', b''))

png_write(out_path, W, H, img)
print(f"Written {out_path} ({os.path.getsize(out_path)} bytes)")
