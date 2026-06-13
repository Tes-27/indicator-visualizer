"""RSI (Relative Strength Index) explainer — labels ภาษาไทย (Sarabun)."""
from manim import *
from theme_v2 import *
from indikit import *

config.background_color = BG_COLOR

# ขาขึ้นยาว (RSI แตะ >90) → ขาลงชัน (RSI ลง <27) → ฟื้น  (ตรวจแล้วแตะทั้งสองโซนจริง)
CLOSES = [50.0, 50.8, 51.7, 52.4, 52.1, 53.0, 53.8, 54.8, 54.5, 55.3, 56.2, 56.9,
          56.7, 57.6, 58.4, 59.4, 60.0, 60.7, 61.5, 60.5, 59.4, 58.5, 57.4, 56.4,
          55.2, 54.2, 53.1, 52.1, 51.0, 50.1, 49.0, 48.0, 46.9, 47.5, 48.4, 49.2, 50.2, 50.9]
N = 14


class RSIExplainer(Scene):
    def construct(self):
        self.show_title()
        self.show_body()

    def show_title(self):
        t = Text("RSI", color=RSI_C, weight=BOLD).scale(2.4)
        sub = Text("Relative Strength Index", color=TEXT).scale(0.7).next_to(t, DOWN, buff=0.3)
        th = Text("ดัชนีกำลังสัมพัทธ์ — วัดโมเมนตัม", font=FONT_TH, color=MUTED).scale(0.55).next_to(sub, DOWN, buff=0.22)
        self.play(Write(t))
        self.play(FadeIn(sub, shift=UP * 0.2), FadeIn(th, shift=UP * 0.2))
        self.wait(1.5)
        self.play(FadeOut(VGroup(t, sub, th)))

    def show_body(self):
        n = len(CLOSES)
        price_ax = Axes(x_range=[0, n + 1, 100], y_range=[46, 62.5, 100],
                        x_length=11.4, y_length=2.5,
                        axis_config={"include_tip": False, "stroke_color": GREY_D, "stroke_width": 2}).to_edge(UP, buff=0.8)
        rsi_ax = Axes(x_range=[0, n + 1, 100], y_range=[0, 100, 100],
                      x_length=11.4, y_length=2.5,
                      axis_config={"include_tip": False, "stroke_color": GREY_D, "stroke_width": 2}).to_edge(DOWN, buff=0.45)

        candles = candlesticks(price_ax, CLOSES, wick=0.18)
        plbl = Text("ราคา (แท่งเทียน)", font=FONT_TH, color=GREY_A).scale(0.42).next_to(price_ax, UP, buff=0.12).align_to(price_ax, LEFT)
        self.play(Create(price_ax), run_time=0.5)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in candles], lag_ratio=0.05), run_time=2.0)
        self.play(FadeIn(plbl))
        self.wait(0.6)

        # ----- สูตรย่อ -----
        formula = MathTex(r"\mathrm{RSI} = 100 - \frac{100}{1+\mathrm{RS}}", color=TEXT).scale(0.8)
        rs = MathTex(r"\mathrm{RS} = \frac{\text{Avg Gain}}{\text{Avg Loss}}", color=RSI_C).scale(0.7)
        fg = VGroup(formula, rs).arrange(DOWN, buff=0.3).move_to(ORIGIN + DOWN * 0.3)
        self.play(candles.animate.set_opacity(0.25), Write(formula))
        self.play(Write(rs))
        cap = Text("เทียบ “แรงขึ้นเฉลี่ย” กับ “แรงลงเฉลี่ย” → บีบให้อยู่ 0–100",
                   font=FONT_TH, color=MUTED).scale(0.46).next_to(fg, DOWN, buff=0.35)
        self.play(FadeIn(cap))
        self.wait(2)
        self.play(FadeOut(VGroup(fg, cap)), candles.animate.set_opacity(1.0))

        # ----- แผง RSI ด้านล่าง: โซน + เส้น -----
        xL, xR = rsi_ax.c2p(0, 0)[0], rsi_ax.c2p(n + 1, 0)[0]

        def zone(lo, hi, color):
            yL, yH = rsi_ax.c2p(0, lo)[1], rsi_ax.c2p(0, hi)[1]
            r = Rectangle(width=xR - xL, height=yH - yL, fill_color=color, fill_opacity=0.13, stroke_width=0)
            r.move_to([(xL + xR) / 2, (yL + yH) / 2, 0])
            return r
        ob = zone(70, 100, DOWN_C)
        os_ = zone(0, 30, UP_C)
        lines = VGroup()
        for lv, col in [(70, DOWN_C), (50, GREY_B), (30, UP_C)]:
            y = rsi_ax.c2p(0, lv)[1]
            ln = DashedLine([xL, y, 0], [xR, y, 0], color=col, stroke_width=1.5, dash_length=0.08).set_opacity(0.6)
            lab = Text(str(lv), color=col).scale(0.4).next_to([xR, y, 0], RIGHT, buff=0.12)
            lines.add(ln, lab)
        self.play(Create(rsi_ax), FadeIn(ob), FadeIn(os_), FadeIn(lines), run_time=1.0)

        rvals = rsi(CLOSES, N)
        rsi_line = plot_line(rsi_ax, rvals, RSI_C, sw=3.5)
        rsi_lbl = Text("เส้น RSI", color=RSI_C, weight=BOLD).scale(0.45).next_to(rsi_ax, UP, buff=0.1).align_to(rsi_ax, LEFT)
        self.play(Create(rsi_line), FadeIn(rsi_lbl), run_time=1.8)
        self.wait(0.8)

        # ----- จุดเด่น: overbought / oversold -----
        idx = [i for i, v in enumerate(rvals) if v is not None]
        imax = max(idx, key=lambda i: rvals[i])
        imin = min(idx, key=lambda i: rvals[i])
        d_ob = Dot(rsi_ax.c2p(imax + 1, rvals[imax]), color=DOWN_C, radius=0.07)
        d_os = Dot(rsi_ax.c2p(imin + 1, rvals[imin]), color=UP_C, radius=0.07)
        t_ob = Text("Overbought (>70) — ซื้อมากไป", font=FONT_TH, color=DOWN_C, weight=BOLD).scale(0.44)
        t_ob.next_to(d_ob, UP, buff=0.12)
        t_os = Text("Oversold (<30) — ขายมากไป", font=FONT_TH, color=UP_C, weight=BOLD).scale(0.44)
        t_os.next_to(d_os, DOWN, buff=0.12)
        self.play(FadeIn(d_ob, scale=0.4), FadeIn(t_ob), Flash(d_ob, color=DOWN_C))
        self.wait(1.2)
        self.play(FadeIn(d_os, scale=0.4), FadeIn(t_os), Flash(d_os, color=UP_C))
        self.wait(2)

        # ----- ปิดท้าย -----
        self.play(FadeOut(VGroup(price_ax, candles, plbl, rsi_ax, ob, os_, lines,
                                 rsi_line, rsi_lbl, d_ob, d_os, t_ob, t_os)))
        tag = Text("RSI > 70 ซื้อมากไป  ·  RSI < 30 ขายมากไป  ·  วัดโมเมนตัม 0–100",
                   font=FONT_TH, color=RSI_C, weight=BOLD).scale(0.56)
        self.play(Write(tag))
        self.wait(2.5)
