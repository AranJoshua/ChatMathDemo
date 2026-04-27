"""
cylinder_volume.py
==================
A single-scene Manim CE v0.20 animation about the volume of a cylinder.

ACT 1 — "What is a cylinder and what are its parts?"
  SPLIT POINT: self.wait(2) after summary line.

ACT 2 — "What is the formula for the volume of a cylinder and where does
  it come from?"
  SPLIT POINT: self.wait(2) after boxed formula.

ACT 3 — "How do you find the volume of a cylinder given its dimensions?"
  SPLIT POINT: self.wait(2) on final answer (final frozen frame).

Run with:
    manim -qh cylinder_volume.py CylinderVolume
"""

from manim import *
import numpy as np

# ── Palette ───────────────────────────────────────────────────────────────────
BLUE_COL  = "#60a5fa"
GOLD_COL  = "#fbbf24"
CORAL_COL = "#f87171"
GREEN_COL = "#4ade80"
GREY_COL  = "#94a3b8"
# ─────────────────────────────────────────────────────────────────────────────


class CylinderVolume(Scene):

    def setup(self):
        self.camera.background_color = BLACK

    def construct(self):
        self.act1()
        self.act2()
        self.act3()

    # =========================================================================
    # HELPER — 2-D cylinder diagram
    # Returns (VGroup of 5 parts, center_bottom, center_top)
    # parts order: [0]=body_fill, [1]=bot_ellipse, [2]=top_ellipse,
    #              [3]=left_line,  [4]=right_line
    # =========================================================================
    def make_cylinder_diagram(self, cx, cy, rx, ry, h,
                               color=BLUE_COL, stroke_w=2.5):
        c_bot = np.array([cx, cy,     0])
        c_top = np.array([cx, cy + h, 0])

        bot = Ellipse(width=2*rx, height=2*ry,
                      color=color, stroke_width=stroke_w)
        bot.move_to(c_bot)

        top = Ellipse(width=2*rx, height=2*ry,
                      color=color, stroke_width=stroke_w)
        top.move_to(c_top)

        left  = Line(c_bot + LEFT*rx,  c_top + LEFT*rx,
                     color=color, stroke_width=stroke_w)
        right = Line(c_bot + RIGHT*rx, c_top + RIGHT*rx,
                     color=color, stroke_width=stroke_w)

        body = Polygon(
            c_bot + LEFT*rx,  c_bot + RIGHT*rx,
            c_top + RIGHT*rx, c_top + LEFT*rx,
            fill_color=color, fill_opacity=0.10, stroke_opacity=0,
        )
        return VGroup(body, bot, top, left, right), c_bot, c_top

    # =========================================================================
    # ACT 1 — Parts of a cylinder
    # =========================================================================
    def act1(self):
        # Title pinned to top
        title = Text("Parts of a Cylinder", color=WHITE, font_size=38)
        title.to_edge(UP, buff=0.35)
        self.play(Write(title), run_time=0.8)
        self.wait(0.2)

        # Cylinder centred horizontally, sits in the middle of the screen
        # Bottom ellipse at y = -0.5 so there is room below for labels
        cx, cy = 0.0, -0.5
        rx, ry, h = 1.5, 0.42, 2.5

        cyl, c_bot, c_top = self.make_cylinder_diagram(cx, cy, rx, ry, h)
        body, bot, top, left, right = cyl

        self.play(FadeIn(body), Create(left), Create(right), run_time=0.8)
        self.play(Create(bot), run_time=0.5)
        self.play(Create(top), run_time=0.5)
        self.wait(0.3)

        # ── Radius line on bottom ellipse ─────────────────────────────────
        r_end  = c_bot + RIGHT*rx
        r_line = Line(c_bot, r_end, color=CORAL_COL, stroke_width=3)
        # Label placed BELOW the bottom ellipse entirely — clear of all strokes
        r_lbl  = MathTex("r", color=CORAL_COL, font_size=34)
        r_lbl.move_to(c_bot + RIGHT*(rx * 0.5) + DOWN*(ry + 0.38))

        self.play(Create(r_line), run_time=0.5)
        self.play(Write(r_lbl), run_time=0.4)
        self.wait(0.2)

        # ── Height double-arrow on the left, label to the left ────────────
        h_start = c_bot + LEFT*(rx + 0.38)
        h_end   = c_top + LEFT*(rx + 0.38)
        h_arrow = DoubleArrow(h_start, h_end, color=GREEN_COL,
                              stroke_width=2.5, buff=0,
                              max_tip_length_to_length_ratio=0.07)
        h_lbl = MathTex("h", color=GREEN_COL, font_size=34)
        h_lbl.next_to(h_arrow, LEFT, buff=0.18)

        self.play(Create(h_arrow), Write(h_lbl), run_time=0.7)
        self.wait(0.2)

        # ── Highlight both circular bases, label on the right ─────────────
        self.play(
            bot.animate.set_color(GOLD_COL).set_stroke(width=4),
            top.animate.set_color(GOLD_COL).set_stroke(width=4),
            run_time=0.5,
        )
        base_lbl = Text("2 congruent\ncircular bases",
                        color=GOLD_COL, font_size=24)
        # Centre the label vertically on the cylinder, to its right
        base_lbl.move_to(
            np.array([cx + rx + 1.5, (c_bot[1] + c_top[1]) / 2, 0])
        )
        self.play(FadeIn(base_lbl), run_time=0.6)
        self.wait(0.3)

        # ── Summary text — centred, snug below the r label ───────────────
        summary_line1 = Text("A cylinder has two congruent circular bases",
                             color=WHITE, font_size=26, weight=BOLD)
        summary_line2 = Text("connected by a curved surface.",
                             color=WHITE, font_size=26, weight=BOLD)
        summary = VGroup(summary_line1, summary_line2).arrange(DOWN, center=True, buff=0.18)
        summary.next_to(r_lbl, DOWN, buff=0.28)
        summary.set_x(0)

        self.play(FadeIn(summary, shift=UP*0.15), run_time=0.8)
        self.wait(2)  # ← FIRST SPLIT POINT

        # Fade everything out cleanly
        self.play(
            FadeOut(title, cyl, r_line, r_lbl, h_arrow, h_lbl,
                    base_lbl, summary),
            run_time=0.9,
        )
        self.wait(0.3)

    # =========================================================================
    # ACT 2 — Formula derivation
    # =========================================================================
    def act2(self):
        title = Text("Volume of a Cylinder", color=WHITE, font_size=38)
        title.to_edge(UP, buff=0.35)
        self.play(Write(title), run_time=0.8)
        self.wait(0.2)

        # ── LEFT column: base circle  (x ≈ -3.8) ─────────────────────────
        circ_cx, circ_cy = -3.6, 0.15
        circ_center = np.array([circ_cx, circ_cy, 0])

        step1_lbl = Text("Start with the base:", color=WHITE,
                         font_size=25)
        step1_lbl.move_to(circ_center + UP*1.6)
        self.play(Write(step1_lbl), run_time=0.5)

        circle = Circle(radius=1.1, color=BLUE_COL, stroke_width=3,
                        fill_color=BLUE_COL, fill_opacity=0.20)
        circle.move_to(circ_center)
        self.play(Create(circle), run_time=0.7)

        # Radius line + label (label above the line, inside circle boundary)
        r_end  = circ_center + RIGHT*1.1
        r_line = Line(circ_center, r_end, color=CORAL_COL, stroke_width=3)
        r_lbl  = MathTex("r", color=CORAL_COL, font_size=28)
        r_lbl.move_to(circ_center + RIGHT*0.55 + UP*0.2)
        self.play(Create(r_line), Write(r_lbl), run_time=0.5)

        # Area label below circle
        area_lbl = MathTex(r"A_{\text{base}} = \pi r^2",
                           color=BLUE_COL, font_size=30)
        area_lbl.move_to(circ_center + DOWN*1.55)
        self.play(Write(area_lbl), run_time=0.7)
        self.wait(0.4)

        # ── RIGHT column: disc stack  (x ≈ +2.2) ─────────────────────────
        step2_lbl = Text("Stack it up by height h:", color=WHITE,
                         font_size=25)
        step2_lbl.move_to(np.array([2.5, 1.75, 0]))
        self.play(FadeIn(step2_lbl), run_time=0.5)

        disc_cx, disc_cy = 2.5, -0.9
        disc_rx, disc_ry = 1.0, 0.26
        n_discs      = 9
        disc_h_total = 2.4
        disc_h       = disc_h_total / n_discs

        discs = VGroup()
        for i in range(n_discs):
            e = Ellipse(width=2*disc_rx, height=2*disc_ry,
                        color=BLUE_COL, stroke_width=1.8,
                        fill_color=BLUE_COL, fill_opacity=0.15)
            e.move_to(np.array([disc_cx, disc_cy + i*disc_h, 0]))
            discs.add(e)

        for disc in discs:
            self.play(FadeIn(disc), run_time=0.09)
        self.wait(0.2)

        # Height arrow right of stack
        ha_x  = disc_cx + disc_rx + 0.28
        h_arr = DoubleArrow(
            np.array([ha_x, disc_cy, 0]),
            np.array([ha_x, disc_cy + disc_h_total, 0]),
            color=GREEN_COL, stroke_width=2.5, buff=0,
            max_tip_length_to_length_ratio=0.07,
        )
        h_lbl2 = MathTex("h", color=GREEN_COL, font_size=30)
        h_lbl2.next_to(h_arr, RIGHT, buff=0.14)
        self.play(Create(h_arr), Write(h_lbl2), run_time=0.6)
        self.wait(0.3)

        # ── Formula build-up, centred, below both columns ─────────────────
        # y positions chosen to sit below the lowest element (~y = -1.6)
        f1 = MathTex(r"V = A_{\text{base}} \times h",
                     color=WHITE, font_size=32)
        f1.move_to(np.array([0, -2.0, 0]))
        self.play(Write(f1), run_time=0.8)
        self.wait(0.25)

        f2 = MathTex(r"V = \pi r^2 \times h",
                     color=WHITE, font_size=32)
        f2.next_to(f1, DOWN, buff=0.30)
        self.play(Write(f2), run_time=0.8)
        self.wait(0.25)

        f3 = MathTex(r"V = \pi r^2 h",
                     color=GOLD_COL, font_size=40)
        f3.next_to(f2, DOWN, buff=0.32)
        self.play(Write(f3), run_time=0.8)
        self.wait(0.2)

        box = SurroundingRectangle(f3, color=GOLD_COL,
                                   buff=0.18, stroke_width=2.5)
        self.play(Create(box), run_time=0.5)
        self.wait(2)  # ← SECOND SPLIT POINT

        self.play(
            FadeOut(title, step1_lbl, circle, r_line, r_lbl, area_lbl,
                    step2_lbl, discs, h_arr, h_lbl2, f1, f2, f3, box),
            run_time=0.9,
        )
        self.wait(0.3)

    # =========================================================================
    # ACT 3 — Worked example
    # =========================================================================
    def act3(self):
        title = Text("Finding the Volume", color=WHITE, font_size=38)
        title.to_edge(UP, buff=0.35)
        self.play(Write(title), run_time=0.8)
        self.wait(0.2)

        # ── Cylinder diagram — pinned to LEFT half ─────────────────────────
        cx, cy = -4.2, -1.1
        rx, ry, h = 1.2, 0.35, 2.6

        cyl, c_bot, c_top = self.make_cylinder_diagram(
            cx, cy, rx, ry, h, color=BLUE_COL
        )
        self.play(
            FadeIn(cyl[0]),
            Create(cyl[3]), Create(cyl[4]),
            Create(cyl[1]), Create(cyl[2]),
            run_time=0.9,
        )
        self.wait(0.2)

        # Radius line on bottom ellipse
        # Label goes BELOW the bottom ellipse — never overlaps the stroke
        r_line = Line(c_bot, c_bot + RIGHT*rx,
                      color=CORAL_COL, stroke_width=3)
        r_lbl  = MathTex(r"r = 5\text{ cm}", color=CORAL_COL, font_size=25)
        r_lbl.move_to(c_bot + DOWN*(ry + 0.35))

        self.play(Create(r_line), Write(r_lbl), run_time=0.6)
        self.wait(0.2)

        # Height double-arrow on RIGHT side of cylinder
        h_start = c_bot + RIGHT*(rx + 0.30)
        h_end   = c_top + RIGHT*(rx + 0.30)
        h_arrow = DoubleArrow(h_start, h_end, color=GREEN_COL,
                              stroke_width=2.5, buff=0,
                              max_tip_length_to_length_ratio=0.07)
        h_lbl = MathTex(r"h = 12\text{ cm}", color=GREEN_COL, font_size=25)
        h_lbl.next_to(h_arrow, RIGHT, buff=0.14)

        self.play(Create(h_arrow), Write(h_lbl), run_time=0.6)
        self.wait(0.4)

        # ── Solution steps — RIGHT half, stacked top-down, NO dimming ─────
        # x = 1.4  (right half), top step at y = 1.7
        sol_x   = 1.4
        sol_top = 1.7
        gap     = 0.70   # vertical gap between steps

        steps = [
            (r"V = \pi r^2 h",                                    GOLD_COL, 32),
            (r"V = \pi (5\text{ cm})^2 (12\text{ cm})",           WHITE,    28),
            (r"V = \pi (25\text{ cm}^2)(12\text{ cm})",           WHITE,    28),
            (r"V = 300\pi \text{ cm}^3",                          WHITE,    30),
            (r"V \approx 942.48 \text{ cm}^3",                    GOLD_COL, 32),
        ]

        mobs = []
        for i, (tex, col, sz) in enumerate(steps):
            mob = MathTex(tex, color=col, font_size=sz)
            mob.move_to(np.array([sol_x, sol_top - i*gap, 0]))
            mobs.append(mob)

        # Write each step; previous steps stay at FULL opacity
        for mob in mobs[:-1]:
            self.play(Write(mob), run_time=0.75)
            self.wait(0.30)

        # Final answer
        self.play(Write(mobs[-1]), run_time=0.85)
        self.wait(0.25)

        # Box around final answer only
        ans_box = SurroundingRectangle(
            mobs[-1], color=GOLD_COL, buff=0.18, stroke_width=2.5
        )
        self.play(Create(ans_box), run_time=0.55)
        self.wait(0.3)

        # ── Animate liquid rising inside cylinder ─────────────────────────
        fill_progress = ValueTracker(0.0)

        def get_liquid_body():
            frac  = fill_progress.get_value()
            cur_h = h * frac
            if cur_h < 0.001:
                return VMobject()
            return Polygon(
                c_bot + LEFT*(rx - 0.06),
                c_bot + RIGHT*(rx - 0.06),
                c_bot + RIGHT*(rx - 0.06) + UP*cur_h,
                c_bot + LEFT*(rx - 0.06)  + UP*cur_h,
                fill_color=BLUE_COL, fill_opacity=0.50,
                stroke_opacity=0,
            )

        # Liquid surface ellipse riding the top of the fill
        def get_liquid_surface():
            frac  = fill_progress.get_value()
            cur_h = h * frac
            surf  = Ellipse(
                width=2*(rx - 0.06), height=2*ry,
                fill_color=BLUE_COL, fill_opacity=0.70,
                stroke_color=BLUE_COL, stroke_width=1.5,
            )
            surf.move_to(c_bot + UP*cur_h)
            return surf

        # Filled bottom cap — always visible once fill starts
        bot_cap = Ellipse(
            width=2*(rx - 0.06), height=2*ry,
            fill_color=BLUE_COL, fill_opacity=0.70,
            stroke_opacity=0,
        )
        bot_cap.move_to(c_bot)

        liquid_body    = always_redraw(get_liquid_body)
        liquid_surface = always_redraw(get_liquid_surface)

        # Add fill layers — bot_cap first (bottom), then body, then surface
        self.add(bot_cap, liquid_body, liquid_surface)
        # Re-add cylinder strokes on top so they stay crisp over the fill
        self.add(cyl[3], cyl[4], cyl[1])

        self.play(
            fill_progress.animate.set_value(1.0),
            run_time=2.0,
            rate_func=linear,
        )
        # Sealed top cap
        top_cap = Ellipse(
            width=2*rx, height=2*ry,
            fill_color=BLUE_COL, fill_opacity=0.70,
            stroke_color=BLUE_COL, stroke_width=2.5,
        )
        top_cap.move_to(c_top)
        self.play(FadeIn(top_cap), run_time=0.3)
        self.wait(0.3)

        # ── Volume label above the cylinder ───────────────────────────────
        glow_lbl = MathTex(r"V \approx 942.48 \text{ cm}^3",
                           color=GOLD_COL, font_size=34)
        glow_lbl.next_to(cyl, UP, buff=0.35)
        glow_lbl.set_x(cx)

        self.play(FadeIn(glow_lbl), run_time=0.9)
        self.wait(2)  # ← THIRD SPLIT POINT 