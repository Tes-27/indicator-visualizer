"""MACD explainer — labels ภาษาไทย (Sarabun).
ใช้ periods เล็ก (5,10,4) เพื่อให้แผง MACD มีจุดพอแสดงการตัด — concept เหมือน 12,26,9 จริง."""
from manim import *
from theme_v2 import *
from indikit import *

config.background_color = BG_COLOR

CLOSES = [100, 101, 100.5, 102, 103, 102.5, 104, 105.5, 106, 107.5, 108.5,
          109.5, 110.5, 111.5, 112, 111, 109.5, 108, 106.5, 105, 104.5,
          105.5, 107, 108.5, 110, 111.5, 113, 113.5, 114.5, 115]
F, S, SIG = 5, 10, 4


class MACDExplainer(Scene):
    def construct(self):
        self.show_title()
        self.show_body()

    def show_title(self):
        t = Text("MACD", color=EMA_C, weight=BOLD).scale(2.2)
        sub = Text("Moving Average Convergence Divergence", color=TEXT).scale(0.52).next_to(t, DOWN, buff=0.3)
        th = Text("ความลู่เข้า–ออกของค่าเฉลี่ยเคลื่อนที่", font=FONT_TH, color=MUTED).scale(0.55).next_to(sub, DOWN, buff=0.22)
        self.play(Write(t))
        self.play(FadeIn(sub, shift=UP * 0.2), FadeIn(th, shift=UP * 0.2))
        self.wait(1.5)
        self.play(FadeOut(VGroup(t, sub, th)))

    def show_body(self):
        n = len(CLOSES)
        m, sig, hist = macd(CLOSES, F, S, SIG)
        mx = max(abs(v) for v in (m + sig + hist) if v is not None) * 1.25

        price_ax = Axes(x_range=[0, n + 1, 100], y_range=[99, 116, 100],
                        x_length=11.4, y_length=2.6,
                        axis_config={"include_tip": False, "stroke_color": GREY_D, "stroke_width": 2}).to_edge(UP, buff=0.75)
        macd_ax = Axes(x_range=[0, n + 1, 100], y_range=[-mx, mx, 100],
                       x_length=11.4, y_length=2.4,
                       axis_config={"include_tip": False, "stroke_color": GREY_D, "stroke_width": 2}).to_edge(DOWN, buff=0.45)

        candles = candlesticks(price_ax, CLOSES, wick=0.3)
        self.play(Create(price_ax), run_time=0.5)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in candles], lag_ratio=0.07), run_time=1.8)
        self.wait(0.3)

        # ----- EMA เร็ว / ช้า -----
        fast_line = plot_line(price_ax, ema(CLOSES, F), FAST_C, sw=3.5)
        slow_line = plot_line(price_ax, ema(CLOSES, S), SLOW_C, sw=3.5)
        leg = VGroup(
            VGroup(Line(ORIGIN, RIGHT * 0.35, color=FAST_C, stroke_width=4),
                   Text("EMA เร็ว", font=FONT_TH, color=FAST_C).scale(0.4)).arrange(RIGHT, buff=0.12),
            VGroup(Line(ORIGIN, RIGHT * 0.35, color=SLOW_C, stroke_width=4),
                   Text("EMA ช้า", font=FONT_TH, color=SLOW_C).scale(0.4)).arrange(RIGHT, buff=0.12),
        ).arrange(RIGHT, buff=0.5).to_corner(UL, buff=0.3)
        self.play(Create(fast_line), Create(slow_line), FadeIn(leg), run_time=1.6)
        self.wait(0.6)

        # ----- concept: MACD = ระยะห่างของ 2 เส้น -----
        gi = 14  # จุดที่ระยะห่างชัด
        p_f = price_ax.c2p(gi + 1, ema(CLOSES, F)[gi])
        p_s = price_ax.c2p(gi + 1, ema(CLOSES, S)[gi])
        gap = DoubleArrow(p_s, p_f, color=ACCENT, buff=0.02, stroke_width=3, tip_length=0.14)
        gap_lbl = Text("MACD = ระยะห่างของ 2 เส้น", font=FONT_TH, color=ACCENT, weight=BOLD).scale(0.46)
        gap_lbl.next_to(gap, RIGHT, buff=0.2)
        self.play(GrowFromCenter(gap), FadeIn(gap_lbl))
        self.wait(1.8)
        self.play(FadeOut(gap), FadeOut(gap_lbl))

        # ----- แผง MACD ด้านล่าง -----
        xL, xR = macd_ax.c2p(0, 0)[0], macd_ax.c2p(n + 1, 0)[0]
        y0 = macd_ax.c2p(0, 0)[1]
        zero = Line([xL, y0, 0], [xR, y0, 0], color=GREY_B, stroke_width=1.5).set_opacity(0.6)
        self.play(Create(macd_ax), Create(zero), run_time=0.8)

        # histogram
        bars = VGroup()
        for i, h in enumerate(hist):
            if h is None:
                continue
            x = macd_ax.c2p(i + 1, 0)[0]
            yh = macd_ax.c2p(i + 1, h)[1]
            bar = Rectangle(width=0.16, height=max(0.02, abs(yh - y0)),
                            fill_color=(UP_C if h >= 0 else DOWN_C), fill_opacity=0.55, stroke_width=0)
            bar.move_to([x, (y0 + yh) / 2, 0])
            bars.add(bar)
        macd_line = plot_line(macd_ax, m, EMA_C, sw=3)
        sig_line = plot_line(macd_ax, sig, SMA_C, sw=3)
        mlbl = VGroup(
            VGroup(Line(ORIGIN, RIGHT * 0.3, color=EMA_C, stroke_width=4),
                   Text("MACD", color=EMA_C).scale(0.38)).arrange(RIGHT, buff=0.1),
            VGroup(Line(ORIGIN, RIGHT * 0.3, color=SMA_C, stroke_width=4),
                   Text("Signal", color=SMA_C).scale(0.38)).arrange(RIGHT, buff=0.1),
        ).arrange(RIGHT, buff=0.4).next_to(macd_ax, UP, buff=0.08).align_to(macd_ax, LEFT)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN if b.get_center()[1] >= y0 else UP) for b in bars], lag_ratio=0.04),
                  run_time=1.2)
        self.play(Create(macd_line), Create(sig_line), FadeIn(mlbl), run_time=1.6)
        self.wait(0.8)

        # ----- จุดเด่น: histogram พลิก = สัญญาณ -----
        # หา index ที่ histogram เปลี่ยนจากลบ→บวก
        cross = None
        for i in range(1, len(hist)):
            if hist[i - 1] is not None and hist[i] is not None and hist[i - 1] < 0 <= hist[i]:
                cross = i
                break
        if cross is not None:
            ring = Circle(radius=0.55, color=UP_C, stroke_width=3).move_to(macd_ax.c2p(cross + 1, 0))
            ins = Text("Histogram พลิกเป็นบวก = MACD ตัดขึ้น = สัญญาณซื้อ",
                       font=FONT_TH, color=UP_C, weight=BOLD).scale(0.46).to_edge(UP, buff=0.3)
            self.play(FadeOut(leg), candles.animate.set_opacity(0.3))
            self.play(Create(ring), FadeIn(ins))
            self.wait(2)
        else:
            ins = ring = VGroup()

        # ----- ปิดท้าย -----
        self.play(FadeOut(VGroup(price_ax, candles, fast_line, slow_line, leg, macd_ax, zero,
                                 bars, macd_line, sig_line, mlbl, ring, ins)))
        tag = Text("MACD = EMA เร็ว − EMA ช้า  ·  ตัด Signal ขึ้น = ซื้อ, ลง = ขาย",
                   font=FONT_TH, color=EMA_C, weight=BOLD).scale(0.56)
        sub = Text("(ค่ามาตรฐานจริง: 12, 26, 9)", font=FONT_TH, color=MUTED).scale(0.45).next_to(tag, DOWN, buff=0.3)
        self.play(Write(tag))
        self.play(FadeIn(sub))
        self.wait(2.5)
