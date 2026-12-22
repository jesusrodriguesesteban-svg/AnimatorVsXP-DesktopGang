import tkinter as tk
import ctypes, random, math, subprocess
from ctypes import wintypes

u32, gdi = ctypes.windll.user32, ctypes.windll.gdi32
class RECT(ctypes.Structure):
    _fields_ = [("l", ctypes.c_long), ("t", ctypes.c_long), ("r", ctypes.c_long), ("b", ctypes.c_long)]
class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

root = tk.Tk()
root.overrideredirect(True)
root.wm_attributes("-topmost", True)
W, H = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry("%dx%d+0+0" % (W, H))
cv = tk.Canvas(root, width=W, height=H, bg="#ff00ff", highlightthickness=0)
cv.pack()
root.update()

hwnd = u32.GetParent(root.winfo_id())
u32.SetWindowLongW(hwnd, -20, u32.GetWindowLongW(hwnd, -20) | 0x80008)
u32.SetLayeredWindowAttributes(hwnd, 0x00FF00FF, 0, 1)

estilhacos, rabiscos, furadas = [], [], {}

def get_wins():
    j = []
    def cb(h, _):
        if h != hwnd and u32.IsWindowVisible(h):
            r = RECT()
            u32.GetWindowRect(h, ctypes.byref(r))
            l, a = r.r - r.l, r.b - r.t
            if 100 < l < W - 20 and 50 < a < H - 50 and r.t > 10:
                j.append((h, r.l, r.t, l, a))
        return True
    u32.EnumWindows(ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)(cb), 0)
    return j

def furar(h, l, a, lx, ly):
    tot = gdi.CreateRectRgn(0, 0, l, a)
    furadas.setdefault(h, []).append((lx - 20, ly - 20, lx + 20, ly + 20))
    for b1, b2, b3, b4 in furadas[h]:
        bur = gdi.CreateRectRgn(b1, b2, b3, b4)
        gdi.CombineRgn(tot, tot, bur, 4)
        gdi.DeleteObject(bur)
    u32.SetWindowRgn(h, tot, True)

gangue = [
    ["#f60", True, W * 0.3, H - 30.0, 2.0, 0.0, True, 1, 0.0, "paz", 60, False, "pincel"],
    ["#f22", False, W * 0.4, H - 30.0, -2.0, 0.0, True, -1, 1.0, "paz", 80, False, "lapis"],
    ["#0af", False, W * 0.5, H - 30.0, 0.0, 0.0, True, 1, 2.0, "papo", 70, False, "borracha"],
    ["#2d4", False, W * 0.6, H - 30.0, 1.8, 0.0, True, 1, 3.0, "paz", 90, False, "laser"],
    ["#fd0", False, W * 0.7, H - 30.0, -1.8, 0.0, True, -1, 4.0, "paz", 50, False, "balde"],
]
raiva, furia_t, rancor, irritou, paint, mxa, mya, drag_b, jan_v = 0, 0, 0, False, False, 0, 0, None, None

def irritar(q):
    global raiva, furia_t, rancor, irritou, paint
    if furia_t > 0: return
    raiva += q
    if raiva >= 45:
        if irritou: rancor = 1
        irritou = True
        furia_t = 1500 if rancor else 250
        if rancor and not paint:
            paint = True
            try: subprocess.Popen(["mspaint.exe"])
            except Exception: pass
        for b in gangue:
            if not b[11]:
                b[9], b[10] = (random.choice(["tacar", "quebrar", "mouse", "ferr"]) if rancor else "mouse"), 60
def c_on(e):
    global drag_b, mxa, mya
    mxa, mya = e.x, e.y
    for b in gangue:
        if abs(e.x - b[2]) < 30 and abs(e.y - (b[3] - 32)) < 38:
            b[11], b[9], b[4], b[5], drag_b = True, "drag", 0.0, 0.0, b
            irritar(45)
            break

def c_mv(e):
    global mxa, mya
    if drag_b:
        drag_b[4], drag_b[5] = (e.x - mxa) * 0.85, (e.y - mya) * 0.85
        drag_b[2], drag_b[3], mxa, mya = float(e.x), float(e.y + 45), e.x, e.y

def c_off(e):
    global drag_b
    if drag_b:
        drag_b[11], drag_b[6], drag_b[9], drag_b = False, False, ("quebrar" if furia_t > 0 else "paz"), None

cv.bind("<ButtonPress-1>", c_on)
cv.bind("<B1-Motion>", c_mv)
cv.bind("<ButtonRelease-1>", c_off)

def desenhar():
    cv.delete("all")
    furia = furia_t > 0
    for rx, ry, rc, rt in rabiscos:
        cv.create_oval(rx - rt, ry - rt, rx + rt, ry + rt, fill=rc, outline="")
    for ex, ey, _, _, ec, et in estilhacos:
        cv.create_rectangle(ex, ey, ex + et, ey + et, fill=ec, outline="#111")
    if furia and rancor:
        cv.create_text(W // 2, 22, text="FURIA TOTAL! %ds" % (furia_t // 50 + 1), fill="#f22", font=("Arial", 14, "bold"))
    for cor, oco, x, y, vx, vy, chao, d, cic, est, tmr, drag, ferr in gangue:
        qx, qy, ox, oy = x, y - 26, x + (2 * d if abs(vx) > 1 else 0), y - 48
        cx, cy = ox + (2 * d if abs(vx) > 1 else 0), oy - 11
        cv.create_oval(cx - 9, cy - 9, cx + 9, cy + 9, outline=cor, fill="" if oco else cor, width=3)
        if furia:
            cv.create_line(cx + 8, cy - 14, cx + 14, cy - 10, fill="#f00", width=2)
            cv.create_line(cx + 14, cy - 14, cx + 8, cy - 10, fill="#f00", width=2)
        elif est == "papo":
            cv.create_oval(cx + 10, cy - 22, cx + 22, cy - 12, outline=cor, width=2)
        cv.create_line(ox, oy, qx, qy, fill=cor, width=3)
        a1 = math.sin(cic * 2.2) * 0.8 if drag else (0.5 * d if not chao else math.sin(cic) * 0.65)
        a2 = -a1 if drag else (-0.4 * d if not chao else math.sin(cic + math.pi) * 0.65)
        for a in (a1, a2):
            jx, jy = qx + math.sin(a) * 14, qy + math.cos(a) * 14
            dj = a - (0.4 * d if abs(vx) > 0.5 or not chao else 0.0)
            cv.create_line(qx, qy, jx, jy, jx + math.sin(dj) * 14, jy + math.cos(dj) * 14, fill=cor, width=3, smooth=True)
        if furia:
            mx2, my2 = ox + 15 * d, oy + 2
            cv.create_line(ox, oy, mx2, my2, fill=cor, width=3)
            if ferr == "pincel":
                cv.create_line(mx2, my2, mx2 + 22 * d, my2 - 14, fill="#8b4513", width=4)
                cv.create_oval(mx2 + 20 * d, my2 - 18, mx2 + 28 * d, my2 - 10, fill="#f60", outline="")
            elif ferr == "lapis":
                cv.create_line(mx2, my2, mx2 + 28 * d, my2 - 6, fill="#fc0", width=4)
            elif ferr == "borracha":
                cv.create_rectangle(mx2, my2 - 8, mx2 + 16 * d, my2 + 4, fill="#f8a", outline="#fff")
            elif ferr == "laser" and tmr % 10 < 5:
                cv.create_line(mx2, my2, W if d == 1 else 0, my2, fill="#0f4", width=10)
            else:
                cv.create_rectangle(mx2, my2 - 10, mx2 + 14 * d, my2 + 6, fill="#ccc", outline="#ff0", width=2)
        else:
            for br in (-a1 * 0.7, -a2 * 0.7):
                bx, by = ox + math.sin(br) * 12, oy + math.cos(br) * 12
                cv.create_line(ox, oy, bx, by, bx + math.sin(br + 0.2 * d) * 12, by + math.cos(br + 0.2 * d) * 12, fill=cor, width=3)

def loop():
    global raiva, furia_t, mxa, mya, jan_v, rabiscos
    if furia_t > 0:
        furia_t -= 1
        if furia_t == 0: raiva = 0
    elif raiva > 0:
        raiva -= 1
    for e in estilhacos[:]:
        e[0] += e[2]; e[1] += e[3]; e[3] += 0.85
        if e[1] > H - 36: e[1], e[3], e[2] = H - 36, -e[3] * 0.35, e[2] * 0.8
        if len(estilhacos) > 45: estilhacos.pop(0)
    if jan_v and u32.IsWindowVisible(jan_v[0]):
        jh, jx, jy, jvx, jvy, jl, ja = jan_v
        jx += jvx; jy += jvy; jvy += 0.9
        if jx < 0 or jx > W - jl: jvx, jx = -jvx * 0.75, max(0, min(W - jl, jx))
        if jy > H - ja - 30: jy, jvy, jvx = H - ja - 30, -jvy * 0.55, jvx * 0.8
        u32.MoveWindow(jh, int(jx), int(jy), jl, ja, True)
        jan_v = None if (abs(jvx) < 1.5 and abs(jvy) < 1.5) else [jh, jx, jy, jvx, jvy, jl, ja]
    else:
        jan_v = None
    pt = POINT()
    u32.GetCursorPos(ctypes.byref(pt))
    vm = math.hypot(pt.x - mxa, pt.y - mya)
    mxa, mya = pt.x, pt.y
    js = get_wins()
    plats = [(0, W, H - 30)] + [(je, je + jl, jt) for _, je, jt, jl, _ in js]
    furia = furia_t > 0
    for b in gangue:
        if b[11]: b[8] += 0.4; continue
        if abs(pt.x - b[2]) < 35 and abs(pt.y - (b[3] - 32)) < 40 and vm > 12: irritar(12)
        b[10] -= 1
        if b[10] <= 0:
            if furia:
                b[9], b[10], b[7] = (random.choice(["tacar", "quebrar", "mouse", "ferr"]) if rancor else "mouse"), random.randint(35, 70), random.choice([-1, 1])
                b[4] = 8.0 * b[7]
            else:
                b[9], b[10] = random.choice(["paz", "paz", "papo", "pulo"]), random.randint(60, 140)
                if b[9] == "paz": b[7] = random.choice([-1, 1]); b[4] = random.uniform(1.5, 3.0) * b[7]
                elif b[9] == "papo": b[4] = 0.0
                elif b[9] == "pulo" and b[6]: b[5], b[6], b[4] = -13.0, False, 3.0 * b[7]
        if furia and b[9] == "mouse":
            dx, dy = pt.x - b[2], (pt.y + 30) - b[3]
            dist = math.hypot(dx, dy)
            if dist > 22:
                b[7] = 1 if dx >= 0 else -1
                b[2] += (dx / dist) * 11.0; b[3] += (dy / dist) * 11.0
            else:
                u32.SetCursorPos(random.choice([15, W - 15]), random.randint(15, H - 50))
                b[9] = "ferr"
        else:
            b[2] += b[4]
            if b[2] < 18: b[2], b[7], b[4] = 18.0, 1, abs(b[4])
            elif b[2] > W - 18: b[2], b[7], b[4] = float(W - 18), -1, -abs(b[4])
            ya, b[3], b[5], b[6] = b[3], b[3] + b[5], b[5] + 0.85, False
            for pe, pd, pt2 in plats:
                if pe <= b[2] <= pd and ya <= pt2 + 10 and b[3] >= pt2 and b[5] >= 0:
                    b[3], b[5], b[6] = float(pt2), 0.0, True
                    break
            if furia and rancor:
                px, py = b[2] + 24 * b[7], b[3] - 46
                if b[12] == "pincel": rabiscos.append((px, py, "#f60", 7))
                elif b[12] == "lapis": rabiscos.append((px, py, "#f22", 3))
                elif b[12] == "borracha": rabiscos = [r for r in rabiscos if math.hypot(r[0] - px, r[1] - py) > 35]
                elif b[12] == "balde" and b[10] % 10 == 0:
                    for _ in range(6): rabiscos.append((px + random.randint(-45, 45), py + random.randint(-45, 45), "#fd0", random.randint(5, 11)))
                if len(rabiscos) > 250: rabiscos.pop(0)
                if js and b[10] % 15 == 0:
                    hj, je, jt, jl, ja = random.choice(js)
                    if b[9] == "tacar" and jan_v is None: jan_v = [hj, float(je), float(jt), random.uniform(-18, 18), -14.0, jl, ja]
                    elif b[9] in ("quebrar", "ferr"):
                        furar(hj, jl, ja, random.randint(20, jl - 20), random.randint(10, min(60, ja - 10)))
                        for _ in range(3): estilhacos.append([je + jl / 2.0, jt + 15, random.uniform(-6, 6), random.uniform(-8, -2), random.choice(["#05e", "#f60", "#0f4", "#fff"]), 8])
        if abs(b[4]) > 0.3 or not b[6]: b[8] += 0.42 if furia else 0.22
    desenhar()
    root.after(20, loop)

def acalmar(e):
    global raiva, furia_t, rabiscos
    raiva, furia_t, rabiscos = 0, 0, []
    for b in gangue: b[9], b[10] = "paz", 60

root.bind("q", lambda e: root.destroy())
root.bind("p", acalmar)
loop()
root.mainloop()
