"""Helper kit สำหรับวิดีโอ indicator — calc + แท่งเทียน + เส้น (สีตรงกับ indicator-visualizer.html)"""
from manim import VGroup, VMobject, Line

# สีให้ตรงกับหน้าเว็บ
UP_C   = "#26a69a"
DOWN_C = "#ef5350"
SMA_C  = "#facc15"
EMA_C  = "#22d3ee"
FAST_C = "#f59e0b"
SLOW_C = "#3b82f6"
RSI_C  = "#a855f7"
WIN_C  = "#58a6ff"


# ---------- การคำนวณ (deterministic) ----------
def sma(closes, N):
    out = [None] * len(closes)
    for i in range(N - 1, len(closes)):
        out[i] = sum(closes[i - N + 1:i + 1]) / N
    return out


def ema(closes, N):
    out = [None] * len(closes)
    a = 2 / (N + 1)
    out[N - 1] = sum(closes[:N]) / N           # seed = SMA ของ N แท่งแรก
    for i in range(N, len(closes)):
        out[i] = closes[i] * a + out[i - 1] * (1 - a)
    return out


def rsi(closes, N):
    out = [None] * len(closes)
    g = l = 0.0
    for i in range(1, N + 1):
        ch = closes[i] - closes[i - 1]
        g += ch if ch >= 0 else 0
        l += -ch if ch < 0 else 0
    ag, al = g / N, l / N
    out[N] = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
    for i in range(N + 1, len(closes)):
        ch = closes[i] - closes[i - 1]
        gg = ch if ch > 0 else 0
        ll = -ch if ch < 0 else 0
        ag = (ag * (N - 1) + gg) / N
        al = (al * (N - 1) + ll) / N
        out[i] = 100.0 if al == 0 else 100 - 100 / (1 + ag / al)
    return out


def macd(closes, f, s, sig):
    ef, es = ema(closes, f), ema(closes, s)
    m = [(ef[i] - es[i]) if (ef[i] is not None and es[i] is not None) else None
         for i in range(len(closes))]
    signal = [None] * len(closes)
    start = next((i for i, v in enumerate(m) if v is not None), None)
    if start is not None and start + sig - 1 < len(closes):
        seed = sum(m[start:start + sig]) / sig
        signal[start + sig - 1] = seed
        a = 2 / (sig + 1)
        for i in range(start + sig, len(closes)):
            signal[i] = m[i] * a + signal[i - 1] * (1 - a)
    hist = [(m[i] - signal[i]) if (m[i] is not None and signal[i] is not None) else None
            for i in range(len(closes))]
    return m, signal, hist


# ---------- วาด ----------
def candlesticks(ax, closes, wick=0.13, first_open_off=0.15):
    g = VGroup()
    for i, c in enumerate(closes):
        o = closes[i - 1] if i > 0 else c - first_open_off
        col = UP_C if c >= o else DOWN_C
        hi, lo = max(o, c) + wick, min(o, c) - wick
        wk = Line(ax.c2p(i + 1, lo), ax.c2p(i + 1, hi), color=col, stroke_width=2)
        bd = Line(ax.c2p(i + 1, o), ax.c2p(i + 1, c), color=col, stroke_width=7)
        g.add(VGroup(wk, bd))
    return g


def find_crosses(fast, slow):
    out = []
    for i in range(1, len(fast)):
        if None in (fast[i], slow[i], fast[i - 1], slow[i - 1]):
            continue
        if fast[i - 1] <= slow[i - 1] and fast[i] > slow[i]:
            out.append((i, 'golden'))
        if fast[i - 1] >= slow[i - 1] and fast[i] < slow[i]:
            out.append((i, 'death'))
    return out


def plot_line(ax, vals, color, sw=4):
    pts = [ax.c2p(i + 1, v) for i, v in enumerate(vals) if v is not None]
    m = VMobject(stroke_color=color, stroke_width=sw)
    m.set_points_as_corners(pts)
    return m
