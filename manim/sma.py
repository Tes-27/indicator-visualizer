"""SMA (Simple Moving Average) explainer — เข้าชุดกับ indicator-visualizer.html
Labels เป็นภาษาไทย (font Sarabun) ตามที่ผู้ใช้ขอ."""
from manim import *
from theme_v2 import *

config.background_color = BG_COLOR

# สีให้ตรงกับหน้าเว็บ
UP_C   = "#26a69a"   # แท่งเขียว
DOWN_C = "#ef5350"   # แท่งแดง
SMA_C  = "#facc15"   # เส้น SMA สีทอง
WIN_C  = "#58a6ff"   # หน้าต่างเลื่อนสีฟ้า

# ราคาปิดสมมติ (trending up + เหวี่ยงเป็น noise)
CLOSES = [3.0, 3.5, 3.1, 3.7, 3.3, 3.9, 3.5, 4.1, 3.8, 4.3, 4.0,
          4.6, 4.2, 4.8, 4.4, 5.0, 4.7, 5.3, 4.9, 5.5, 5.1, 5.6]
N = 5  # ขนาดหน้าต่าง


class SMAExplainer(Scene):
    def construct(self):
        self.show_title()
        self.show_body()

    # ---------- หัวเรื่อง ----------
    def show_title(self):
        t = Text("SMA", color=SMA_C, weight=BOLD).scale(2.4)
        sub = Text("Simple Moving Average", color=TEXT).scale(0.72).next_to(t, DOWN, buff=0.3)
        th = Text("ค่าเฉลี่ยเคลื่อนที่อย่างง่าย", font=FONT_TH, color=MUTED).scale(0.55).next_to(sub, DOWN, buff=0.22)
        self.play(Write(t))
        self.play(FadeIn(sub, shift=UP * 0.2), FadeIn(th, shift=UP * 0.2))
        self.wait(1.5)
        self.play(FadeOut(VGroup(t, sub, th)))

    # ---------- เนื้อหา ----------
    def show_body(self):
        n = len(CLOSES)
        ax = Axes(
            x_range=[0, n + 1, 100], y_range=[2.4, 6.0, 100],
            x_length=11.4, y_length=5.0,
            axis_config={"include_tip": False, "stroke_color": GREY_D, "stroke_width": 2},
        ).to_edge(DOWN, buff=0.55)
        top_y = ax.c2p(0, 6.0)[1]
        bot_y = ax.c2p(0, 2.4)[1]

        def cx(i):           # ตำแหน่ง x ของแท่ง i (วางไว้ที่ i+1)
            return ax.c2p(i + 1, 0)[0]

        def smav(j):         # SMA ที่แท่ง j = เฉลี่ย CLOSES[j-N+1..j]
            return sum(CLOSES[j - N + 1: j + 1]) / N

        def sma_pt(j):
            return ax.c2p(j + 1, smav(j))

        # ----- แท่งเทียน -----
        candles = VGroup()
        for i, c in enumerate(CLOSES):
            o = CLOSES[i - 1] if i > 0 else c - 0.15
            col = UP_C if c >= o else DOWN_C
            hi, lo = max(o, c) + 0.13, min(o, c) - 0.13
            wick = Line(ax.c2p(i + 1, lo), ax.c2p(i + 1, hi), color=col, stroke_width=2)
            body = Line(ax.c2p(i + 1, o), ax.c2p(i + 1, c), color=col, stroke_width=7)
            candles.add(VGroup(wick, body))

        cap = Text("ราคาหุ้น = แท่งเทียน (เหวี่ยงขึ้นลงเป็น noise)", font=FONT_TH, color=GREY_A).scale(0.5).to_edge(UP, buff=0.45)
        self.play(Create(ax), run_time=0.6)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in candles], lag_ratio=0.12), run_time=2.2)
        self.play(FadeIn(cap))
        self.wait(1.3)
        self.play(FadeOut(cap))

        # ----- หน้าต่างเลื่อน + สร้างเส้น SMA -----
        def make_box(j):
            xl, xr = cx(j - N + 1), cx(j)
            box = Rectangle(width=(xr - xl) + 0.46, height=top_y - bot_y,
                            stroke_color=WIN_C, stroke_width=2,
                            fill_color=WIN_C, fill_opacity=0.13)
            box.move_to([(xl + xr) / 2, (top_y + bot_y) / 2, 0])
            return box

        box = make_box(N - 1)
        ftxt = Text("เฉลี่ยราคาปิด 5 แท่งในกรอบ  →  จุด SMA 1 จุด",
                    font=FONT_TH, color=WIN_C).scale(0.52).to_edge(UP, buff=0.45)
        self.play(FadeIn(box), FadeIn(ftxt))

        first = Dot(sma_pt(N - 1), color=SMA_C, radius=0.07)
        self.play(FadeIn(first, scale=0.4))
        self.wait(1.2)

        mid_y = (top_y + bot_y) / 2
        prev = sma_pt(N - 1)
        sma_grp = VGroup(first)
        for j in range(N, n):
            cx_center = (cx(j - N + 1) + cx(j)) / 2   # เลื่อนกล่องแบบแข็ง (ไม่ให้ morph บิด)
            pt = sma_pt(j)
            seg = Line(prev, pt, color=SMA_C, stroke_width=4)
            dot = Dot(pt, color=SMA_C, radius=0.055)
            rt = 0.7 if j < N + 3 else 0.22
            self.play(box.animate.move_to([cx_center, mid_y, 0]), Create(seg), FadeIn(dot), run_time=rt)
            prev = pt
            sma_grp.add(seg, dot)
        self.wait(0.8)
        self.play(FadeOut(box), FadeOut(ftxt))

        # ----- เน้น: น้ำหนักเท่ากันทุกแท่ง -----
        bars = VGroup(*[Rectangle(width=0.34, height=0.75, fill_color=SMA_C,
                                  fill_opacity=0.85, stroke_width=0) for _ in range(5)]).arrange(RIGHT, buff=0.13)
        wlbl = Text("ทุกแท่งน้ำหนักเท่ากัน — ไม่ว่าเก่าหรือใหม่", font=FONT_TH, color=TEXT).scale(0.5)
        wg = VGroup(bars, wlbl).arrange(DOWN, buff=0.22).to_edge(UP, buff=0.4)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.12), FadeIn(wlbl))
        self.play(Indicate(bars, color=SMA_C, scale_factor=1.12))
        self.wait(1.2)
        self.play(FadeOut(wg))

        # ----- จุดพีค: SMA เกิดทีหลังราคา (lag) -----
        close_pts = [ax.c2p(i + 1, CLOSES[i]) for i in range(n)]
        price_line = VMobject(stroke_color=GREY_A, stroke_width=2.5).set_points_as_corners(close_pts)
        # หรี่แท่งเทียนลงให้ 2 เส้นเด่น: ขาวซิกแซก = ราคา, ทองเรียบ = SMA
        self.play(candles.animate.set_opacity(0.22), Create(price_line), run_time=1.2)
        pl_lbl = Text("ราคาปิด", font=FONT_TH, color=GREY_A).scale(0.42).next_to(close_pts[0], UP, buff=0.15)
        sm_lbl = Text("SMA", color=SMA_C, weight=BOLD).scale(0.45).next_to(sma_pt(N - 1), DOWN, buff=0.15)
        self.play(FadeIn(pl_lbl), FadeIn(sm_lbl))
        self.wait(0.5)

        jx = n - 3  # เว้นขอบขวาให้ลูกศรไม่ชิดเกินไป
        gap = DoubleArrow(sma_pt(jx), ax.c2p(jx + 1, CLOSES[jx]),
                          color=ACCENT, buff=0.04, stroke_width=3, tip_length=0.18)
        lag_lbl = Text("SMA ตามหลังราคาเสมอ (lag)", font=FONT_TH, color=ACCENT, weight=BOLD).scale(0.56)
        lag_lbl.to_edge(UP, buff=0.45)
        self.play(GrowFromCenter(gap), FadeIn(lag_lbl), Indicate(sma_grp, color=SMA_C, scale_factor=1.0))
        self.wait(2)

        # ----- ปิดท้าย -----
        self.play(FadeOut(VGroup(ax, candles, price_line, sma_grp, gap, lag_lbl, pl_lbl, sm_lbl)))
        tag = Text("SMA = เฉลี่ย N แท่งล่าสุด  ·  เรียบกว่า แต่ช้ากว่าราคา",
                   font=FONT_TH, color=SMA_C, weight=BOLD).scale(0.62)
        self.play(Write(tag))
        self.wait(2.5)
