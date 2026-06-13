"""EMA Crossover explainer — Golden/Death Cross. labels ภาษาไทย (Sarabun)."""
from manim import *
from theme_v2 import *
from indikit import *

config.background_color = BG_COLOR

CLOSES = [50, 51, 52, 53, 54, 55, 56, 57, 57.5, 57,
          56, 54.5, 53, 51.5, 50, 48.5, 47, 46, 46.5, 47,
          48, 49.5, 51, 52.5, 54, 55.5, 57, 58, 58.5, 58]
F, S = 5, 12


class CrossExplainer(Scene):
    def construct(self):
        self.show_title()
        self.show_body()

    def show_title(self):
        t = Text("EMA Cross", color=FAST_C, weight=BOLD).scale(1.9)
        sub = Text("Exponential Moving Average Crossover", color=TEXT).scale(0.55).next_to(t, DOWN, buff=0.3)
        th = Text("จุดตัดของเส้นค่าเฉลี่ยเร็ว–ช้า", font=FONT_TH, color=MUTED).scale(0.55).next_to(sub, DOWN, buff=0.22)
        self.play(Write(t))
        self.play(FadeIn(sub, shift=UP * 0.2), FadeIn(th, shift=UP * 0.2))
        self.wait(1.5)
        self.play(FadeOut(VGroup(t, sub, th)))

    def show_body(self):
        n = len(CLOSES)
        ax = Axes(x_range=[0, n + 1, 100], y_range=[45, 59.5, 100],
                  x_length=11.4, y_length=4.7,
                  axis_config={"include_tip": False, "stroke_color": GREY_D, "stroke_width": 2}).to_edge(DOWN, buff=0.5)

        candles = candlesticks(ax, CLOSES, wick=0.22)
        self.play(Create(ax), run_time=0.5)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in candles], lag_ratio=0.07), run_time=1.8)
        self.wait(0.3)

        # ----- สองเส้น EMA -----
        fvals, svals = ema(CLOSES, F), ema(CLOSES, S)
        fast_line = plot_line(ax, fvals, FAST_C, sw=3.5)
        slow_line = plot_line(ax, svals, SLOW_C, sw=3.5)
        leg = VGroup(
            VGroup(Line(ORIGIN, RIGHT * 0.35, color=FAST_C, stroke_width=4),
                   Text("EMA เร็ว", font=FONT_TH, color=FAST_C).scale(0.42)).arrange(RIGHT, buff=0.12),
            VGroup(Line(ORIGIN, RIGHT * 0.35, color=SLOW_C, stroke_width=4),
                   Text("EMA ช้า", font=FONT_TH, color=SLOW_C).scale(0.42)).arrange(RIGHT, buff=0.12),
        ).arrange(RIGHT, buff=0.6).to_corner(UL, buff=0.35)
        self.play(Create(fast_line), Create(slow_line), FadeIn(leg), run_time=1.8)
        self.wait(0.5)

        concept = Text("เส้นเร็วไวกว่า — เมื่อมันตัดเส้นช้า = แนวโน้มกำลังเปลี่ยน",
                       font=FONT_TH, color=GREY_A).scale(0.5).to_edge(UP, buff=0.4)
        self.play(FadeIn(concept))
        self.wait(1.5)
        self.play(FadeOut(concept), candles.animate.set_opacity(0.3))

        crosses = find_crosses(fvals, svals)

        def mark(i, kind):
            pt = ax.c2p(i + 1, fvals[i])
            golden = kind == 'golden'
            col = UP_C if golden else DOWN_C
            ring = Circle(radius=0.5, color=col, stroke_width=3).move_to(pt)
            if golden:
                arr = Arrow(pt + DOWN * 1.3, pt + DOWN * 0.5, color=col, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.4)
                label = Text("Golden Cross", color=col, weight=BOLD).scale(0.5)
                thai = Text("เส้นเร็วตัดขึ้น = สัญญาณซื้อ", font=FONT_TH, color=col).scale(0.42)
                lab = VGroup(label, thai).arrange(DOWN, buff=0.1).next_to(ring, UP, buff=0.2)
            else:
                arr = Arrow(pt + UP * 1.4, pt + UP * 0.55, color=col, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.4)
                label = Text("Death Cross", color=col, weight=BOLD).scale(0.5)
                thai = Text("เส้นเร็วตัดลง = สัญญาณขาย", font=FONT_TH, color=col).scale(0.42)
                lab = VGroup(label, thai).arrange(DOWN, buff=0.1).next_to(arr, UP, buff=0.18)
            return VGroup(ring, arr, lab), ring

        marks = []
        for i, kind in crosses:
            grp, ring = mark(i, kind)
            self.play(Create(ring), GrowArrow(grp[1]), FadeIn(grp[2]),
                      Flash(ax.c2p(i + 1, fvals[i]), color=ring.get_color()))
            self.wait(2)
            marks.append(grp)

        # ----- ปิดท้าย -----
        self.play(FadeOut(VGroup(ax, candles, fast_line, slow_line, leg, *marks)))
        tag = Text("เส้นเร็วตัดขึ้น = ซื้อ (Golden)  ·  ตัดลง = ขาย (Death)",
                   font=FONT_TH, color=FAST_C, weight=BOLD).scale(0.58)
        sub = Text("(คู่ยอดนิยม: EMA 12 / 26)", font=FONT_TH, color=MUTED).scale(0.45).next_to(tag, DOWN, buff=0.3)
        self.play(Write(tag))
        self.play(FadeIn(sub))
        self.wait(2.5)
