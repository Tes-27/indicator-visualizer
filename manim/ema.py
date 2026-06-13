"""EMA (Exponential Moving Average) explainer — labels ภาษาไทย (Sarabun)."""
from manim import *
from theme_v2 import *
from indikit import *

config.background_color = BG_COLOR

CLOSES = [3.5, 3.8, 4.1, 4.4, 4.7, 5.0, 5.2, 5.4, 5.5, 5.3,
          4.9, 4.4, 4.0, 3.7, 3.6, 3.9, 4.3, 4.8, 5.2, 5.5]
N = 5


class EMAExplainer(Scene):
    def construct(self):
        self.show_title()
        self.show_body()

    def show_title(self):
        t = Text("EMA", color=EMA_C, weight=BOLD).scale(2.4)
        sub = Text("Exponential Moving Average", color=TEXT).scale(0.66).next_to(t, DOWN, buff=0.3)
        th = Text("ค่าเฉลี่ยเคลื่อนที่แบบถ่วงน้ำหนัก", font=FONT_TH, color=MUTED).scale(0.55).next_to(sub, DOWN, buff=0.22)
        self.play(Write(t))
        self.play(FadeIn(sub, shift=UP * 0.2), FadeIn(th, shift=UP * 0.2))
        self.wait(1.5)
        self.play(FadeOut(VGroup(t, sub, th)))

    def show_body(self):
        n = len(CLOSES)
        ax = Axes(x_range=[0, n + 1, 100], y_range=[3.2, 5.9, 100],
                  x_length=11.4, y_length=4.7,
                  axis_config={"include_tip": False, "stroke_color": GREY_D, "stroke_width": 2}).to_edge(DOWN, buff=0.5)

        candles = candlesticks(ax, CLOSES, wick=0.1)
        self.play(Create(ax), run_time=0.5)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in candles], lag_ratio=0.1), run_time=2.0)
        self.wait(0.4)

        # ----- เส้น SMA เดิม (ช้า) -----
        sma_line = plot_line(ax, sma(CLOSES, N), SMA_C, sw=4)
        sma_lbl = Text("SMA — เฉลี่ยแบบเดิม (ช้า)", font=FONT_TH, color=SMA_C).scale(0.5).to_edge(UP, buff=0.45)
        self.play(Create(sma_line), FadeIn(sma_lbl), run_time=1.4)
        self.wait(1.0)
        self.play(FadeOut(sma_lbl))

        # ----- เน้น: น้ำหนัก SMA เท่ากัน vs EMA จางลง -----
        def bars(heights, color):
            return VGroup(*[Rectangle(width=0.32, height=h, fill_color=color,
                                      fill_opacity=0.9, stroke_width=0) for h in heights]
                          ).arrange(RIGHT, buff=0.1, aligned_edge=DOWN)
        sma_bars = bars([0.7] * 5, SMA_C)
        ema_bars = bars([0.22, 0.34, 0.5, 0.7, 0.95], EMA_C)
        g_sma = VGroup(sma_bars, Text("SMA — เท่ากันหมด", font=FONT_TH, color=SMA_C).scale(0.42)).arrange(DOWN, buff=0.18)
        g_ema = VGroup(ema_bars, Text("EMA — ล่าสุดหนักสุด", font=FONT_TH, color=EMA_C).scale(0.42)).arrange(DOWN, buff=0.18)
        panel = VGroup(g_sma, g_ema).arrange(RIGHT, buff=1.3).to_edge(UP, buff=0.35)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in sma_bars], lag_ratio=0.1),
                  FadeIn(g_sma[1]), run_time=1.0)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in ema_bars], lag_ratio=0.1),
                  FadeIn(g_ema[1]), run_time=1.0)
        self.play(Indicate(ema_bars, color=EMA_C, scale_factor=1.12))
        self.wait(1.2)

        # ----- สูตร -----
        formula = MathTex(r"\mathrm{EMA} = P\,\alpha \;+\; \mathrm{EMA}_{prev}\,(1-\alpha)",
                          color=TEXT).scale(0.85)
        alpha = MathTex(r"\alpha = \frac{2}{N+1}", color=EMA_C).scale(0.85)
        fg = VGroup(formula, alpha).arrange(DOWN, buff=0.3).move_to(ORIGIN + UP * 0.2)
        self.play(FadeOut(panel), candles.animate.set_opacity(0.14), sma_line.animate.set_stroke(opacity=0.22))
        self.play(Write(formula))
        self.play(Write(alpha))
        cap = Text("ราคาล่าสุดมีน้ำหนัก α  ·  อดีตทั้งหมดมีน้ำหนัก (1−α)",
                   font=FONT_TH, color=MUTED).scale(0.5).next_to(fg, DOWN, buff=0.4)
        self.play(FadeIn(cap))
        self.wait(2)
        self.play(FadeOut(VGroup(fg, cap)), candles.animate.set_opacity(1.0), sma_line.animate.set_stroke(opacity=1.0))

        # ----- เส้น EMA (ไวกว่า) -----
        ema_line = plot_line(ax, ema(CLOSES, N), EMA_C, sw=4)
        ema_lbl = Text("EMA — วิ่งตามราคาไวกว่า", font=FONT_TH, color=EMA_C).scale(0.5).to_edge(UP, buff=0.45)
        self.play(Create(ema_line), FadeIn(ema_lbl), run_time=1.6)
        self.wait(1.0)

        # ----- จุดเด่น: EMA จับการกลับตัวก่อน (รอบจุดต่ำสุด) -----
        trough = 14
        ring = Circle(radius=1.0, color=ACCENT, stroke_width=3).move_to(ax.c2p(trough + 1.5, 3.95))
        ins = Text("EMA จับการกลับตัวก่อน (lag น้อยกว่า)", font=FONT_TH, color=ACCENT, weight=BOLD).scale(0.5)
        ins.next_to(ring, UP, buff=0.25).shift(RIGHT * 0.3)
        self.play(Create(ring), FadeIn(ins), candles.animate.set_opacity(0.3))
        self.wait(2)

        # ----- ปิดท้าย -----
        self.play(FadeOut(VGroup(ax, candles, sma_line, ema_line, ema_lbl, ring, ins)))
        tag = Text("EMA = ถ่วงน้ำหนักราคาล่าสุด  ·  ไวกว่า SMA แต่เหวี่ยงกว่า",
                   font=FONT_TH, color=EMA_C, weight=BOLD).scale(0.6)
        self.play(Write(tag))
        self.wait(2.5)
