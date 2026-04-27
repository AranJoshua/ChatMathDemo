from manim import *

class IntersectionStory(Scene):
    def construct(self):
        self.camera.background_color = "#0d0d1a"

        # ══════════════════════════════════════════════════════════════════════
        # SCENE 1 — Opening question
        # ══════════════════════════════════════════════════════════════════════
        q1_top = Text("What is the solution to", font_size=38, color="#aaccff", weight=BOLD)
        eq_line = VGroup(
            MathTex("y = 2x + 1", color="#00e5ff", font_size=50),
            Text("and", font_size=36, color="#ccccdd", weight=BOLD),
            MathTex("y = -x + 4?", color="#ff1493", font_size=50),
        ).arrange(RIGHT, buff=0.25)
        q1_grp = VGroup(q1_top, eq_line).arrange(DOWN, buff=0.45, center=True)
        q1_grp.move_to(ORIGIN)

        self.play(FadeIn(q1_top, shift=UP * 0.2), run_time=0.8)
        self.play(
            LaggedStart(
                FadeIn(eq_line[0], shift=UP * 0.15),
                FadeIn(eq_line[1], shift=UP * 0.15),
                FadeIn(eq_line[2], shift=UP * 0.15),
                lag_ratio=0.25,
            ),
            run_time=1.1,
        )
        self.wait(2.2)
        self.play(FadeOut(q1_grp), run_time=0.7)
        self.wait(0.2)

        # ══════════════════════════════════════════════════════════════════════
        # SCENE 2 — Full-screen coordinate plane + lines
        # ══════════════════════════════════════════════════════════════════════
        def make_axes(x_len, y_len, center, font_sz):
            return Axes(
                x_range=[-1, 5, 1],
                y_range=[-1, 7, 1],
                x_length=x_len,
                y_length=y_len,
                axis_config={
                    "color": "#aaaacc",
                    "stroke_width": 2,
                    "include_numbers": True,
                    "font_size": font_sz,
                    "numbers_to_include": [1, 2, 3, 4],
                    "decimal_number_config": {"color": "#aaaacc", "num_decimal_places": 0},
                },
                tips=True,
            ).move_to(center)

        axes = make_axes(6.5, 6.5, ORIGIN, 22)
        x_lbl = axes.get_x_axis_label("x", direction=RIGHT, buff=0.15).set_color("#aaaacc")
        y_lbl = axes.get_y_axis_label("y", direction=UP, buff=0.15).set_color("#aaaacc")
        grid = NumberPlane(
            x_range=[-1, 5, 1], y_range=[-1, 7, 1],
            x_length=6.5, y_length=6.5,
            background_line_style={"stroke_color": "#1e1e3a", "stroke_width": 1.5},
            axis_config={"stroke_opacity": 0},
        ).move_to(ORIGIN)

        self.play(FadeIn(grid), Create(axes), FadeIn(x_lbl), FadeIn(y_lbl), run_time=1.4)
        self.wait(0.2)

        # y = 2x+1: draw line, then label sticks to the top-end of the line
        line1 = axes.plot(lambda x: 2*x+1, x_range=[-0.4, 2.85], color="#00e5ff", stroke_width=3)
        lbl1 = MathTex("y=2x+1", color="#00e5ff", font_size=28)
        lbl1.set_stroke(color="#00e5ff", width=0.8)
        # End of line is at x=2.85 → top-right; put label to the RIGHT of that point
        lbl1.next_to(axes.c2p(2.85, 2*2.85+1), RIGHT, buff=0.12)

        # y = -x+4: label at the right end of line (x≈4.8, y≈-0.8) — put label BELOW
        line2 = axes.plot(lambda x: -x+4, x_range=[-0.2, 4.8], color="#ff1493", stroke_width=3)
        lbl2 = MathTex("y=-x+4", color="#ff1493", font_size=28)
        lbl2.set_stroke(color="#ff1493", width=0.8)
        lbl2.next_to(axes.c2p(4.8, -4.8+4), DOWN, buff=0.12)

        self.play(Create(line1), run_time=1.6)
        self.play(Write(lbl1), run_time=0.6)
        self.wait(0.3)
        self.play(Create(line2), run_time=1.6)
        self.play(Write(lbl2), run_time=0.6)
        self.wait(1.2)

        # ══════════════════════════════════════════════════════════════════════
        # SCENE 3 — Second question
        # ══════════════════════════════════════════════════════════════════════
        self.play(FadeOut(Group(grid, axes, x_lbl, y_lbl, line1, lbl1, line2, lbl2)), run_time=0.6)

        q2 = VGroup(
            Text("How do we find", font_size=46, color=WHITE, weight=BOLD),
            Text("where they meet?", font_size=46, color="#ffd700", weight=BOLD),
        ).arrange(DOWN, buff=0.35, center=True).move_to(ORIGIN)

        self.play(
            LaggedStart(FadeIn(q2[0], shift=UP*0.2), FadeIn(q2[1], shift=UP*0.2), lag_ratio=0.4),
            run_time=1.0,
        )
        self.wait(2.0)
        self.play(FadeOut(q2), run_time=0.6)
        self.wait(0.3)

        # ══════════════════════════════════════════════════════════════════════
        # SCENE 4 — Split screen
        # ══════════════════════════════════════════════════════════════════════
        LC = LEFT * 3.1 + DOWN * 0.2
        RX = 3.15

        axes2 = make_axes(5.0, 5.0, LC, 18)
        x_lbl2 = axes2.get_x_axis_label("x", direction=RIGHT, buff=0.12).set_color("#aaaacc")
        y_lbl2 = axes2.get_y_axis_label("y", direction=UP, buff=0.12).set_color("#aaaacc")
        grid2 = NumberPlane(
            x_range=[-1, 5, 1], y_range=[-1, 7, 1],
            x_length=5.0, y_length=5.0,
            background_line_style={"stroke_color": "#1e1e3a", "stroke_width": 1.5},
            axis_config={"stroke_opacity": 0},
        ).move_to(LC)

        line1b = axes2.plot(lambda x: 2*x+1, x_range=[-0.4, 2.85], color="#00e5ff", stroke_width=2.5)
        lbl1b = MathTex("y=2x+1", color="#00e5ff", font_size=18)
        lbl1b.set_stroke(color="#00e5ff", width=0.7)
        lbl1b.next_to(axes2.c2p(2.85, 2*2.85+1), RIGHT, buff=0.08)

        line2b = axes2.plot(lambda x: -x+4, x_range=[-0.2, 4.8], color="#ff1493", stroke_width=2.5)
        lbl2b = MathTex("y=-x+4", color="#ff1493", font_size=18)
        lbl2b.set_stroke(color="#ff1493", width=0.7)
        lbl2b.next_to(axes2.c2p(4.8, -4.8+4), DOWN, buff=0.08)

        self.play(FadeIn(grid2), Create(axes2), FadeIn(x_lbl2), FadeIn(y_lbl2), run_time=1.0)
        self.play(Create(line1b), Create(line2b), run_time=1.1)
        self.play(Write(lbl1b), Write(lbl2b), run_time=0.7)
        self.wait(0.3)

        divider = Line(UP * 3.8, DOWN * 3.8, color="#333366", stroke_width=2).move_to(RIGHT * 0.55)
        self.play(Create(divider), run_time=0.4)

        # Algebra title
        title_alg = Text("Substitution", font_size=26, color="#ffd700", weight=BOLD)
        title_alg.move_to(RIGHT * RX + UP * 3.15)
        self.play(FadeIn(title_alg, shift=UP * 0.15), run_time=0.6)
        self.wait(0.2)

        # Steps — annotation lines in bright white-grey (#bbbbcc), readable on black
        steps_raw = [
            (r"\text{Set equal:}",            "#bbbbcc"),   # 0
            (r"2x + 1 = -x + 4",              "#ffffff"),   # 1
            (r"2x + x = 4 - 1",               "#ffffff"),   # 2
            (r"3x = 3",                        "#ffffff"),   # 3
            (r"x = 1",                         "#00e5ff"),   # 4
            (r"\text{Substitute } x = 1\text{:}", "#bbbbcc"), # 5
            (r"y = 2(1) + 1 = 3",             "#ff1493"),   # 6
            (r"\therefore\ (x,y) = (1,3)",    "#ffd700"),   # 7
        ]

        step_mobs = []
        start_y = 2.45
        gap = 0.72
        for i, (tex, col) in enumerate(steps_raw):
            mob = MathTex(tex, color=col, font_size=27)
            mob.set_stroke(color=col, width=0.8, background=False)
            mob.move_to(RIGHT * RX + UP * (start_y - i * gap))
            step_mobs.append(mob)

        for mob in step_mobs[:4]:
            self.play(Write(mob), run_time=0.75)
            self.wait(0.3)

        # x=1 → vertical dashed line
        self.play(Write(step_mobs[4]), run_time=0.8)
        self.wait(0.2)
        vline = axes2.get_vertical_line(
            axes2.c2p(1, 3),
            line_config={"dashed_ratio": 0.6, "color": "#00e5ff", "stroke_width": 2.5},
        )
        self.play(Create(vline), run_time=0.6)
        self.play(vline.animate.set_color(WHITE), rate_func=there_and_back, run_time=0.4)
        self.play(vline.animate.set_color("#00e5ff").set_stroke(opacity=0.85), run_time=0.15)
        self.wait(0.2)

        self.play(Write(step_mobs[5]), run_time=0.75)
        self.wait(0.2)
        self.play(Write(step_mobs[6]), run_time=0.8)
        self.wait(0.2)

        # y=3 → horizontal dashed line
        hline = axes2.get_horizontal_line(
            axes2.c2p(1, 3),
            line_config={"dashed_ratio": 0.6, "color": "#ff1493", "stroke_width": 2.5},
        )
        self.play(Create(hline), run_time=0.6)
        self.play(hline.animate.set_color(WHITE), rate_func=there_and_back, run_time=0.4)
        self.play(hline.animate.set_color("#ff1493").set_stroke(opacity=0.85), run_time=0.15)
        self.wait(0.3)

        # ══════════════════════════════════════════════════════════════════════
        # SCENE 5 — Intersection glow
        # ══════════════════════════════════════════════════════════════════════
        dot = Dot(axes2.c2p(1, 3), radius=0.11, color="#ffd700", z_index=5)
        glow1 = dot.copy().set_color(YELLOW).set_opacity(0.5).scale(2.5)
        glow2 = dot.copy().set_color(WHITE).set_opacity(0.25).scale(4.5)

        # Label goes straight ABOVE the dot — no overlap possible
        pt_label = MathTex("(1,3)", color="#ffd700", font_size=22)
        pt_label.set_stroke(color="#ffd700", width=0.8)
        pt_label.next_to(axes2.c2p(1, 3), UP, buff=0.45)

        self.play(FadeIn(glow2, scale=0.3), FadeIn(glow1, scale=0.3), FadeIn(dot, scale=0.3), run_time=0.7)
        self.play(glow1.animate.scale(1.6).set_opacity(0), glow2.animate.scale(1.6).set_opacity(0), run_time=0.8)

        self.play(Write(step_mobs[7]), run_time=0.9)
        self.play(Write(pt_label), run_time=0.6)

        pulse = dot.copy().set_color(WHITE).set_opacity(0.7)
        self.play(pulse.animate.scale(4).set_opacity(0), dot.animate.set_color(WHITE), run_time=0.8)
        self.play(dot.animate.set_color("#ffd700"), run_time=0.25)

        box = SurroundingRectangle(step_mobs[7], color="#ffd700", buff=0.14, stroke_width=2.5, corner_radius=0.1)
        self.play(Create(box), run_time=0.6)

        self.wait(2.5)

        self.play(FadeOut(Group(*self.mobjects)), run_time=1.4)
        self.wait(0.5)