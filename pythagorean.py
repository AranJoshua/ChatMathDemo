from manim import *
import numpy as np

class PythagoreanTheorem(Scene):
    def construct(self):
        S         = 0.42
        SW_BLOCK  = 1.0
        SW_BORDER = 2.5
        BLUE_C  = "#4A9EFF"
        GREEN_C = "#2ECC71"
        RED_C   = "#FF5555"

        # ── Title ─────────────────────────────────────────────────────
        title = Text("Pythagorean Theorem", font_size=40, weight=BOLD, color=WHITE)
        title.move_to(UP * 3.55)
        underline = Line(
            title.get_left() + RIGHT * 0.1,
            title.get_right() - RIGHT * 0.1,
            color=WHITE, stroke_width=1.5
        ).next_to(title, DOWN, buff=0.07)

        # ── Equations (right column) ──────────────────────────────────
        eq_sym = MathTex("a^2", "+", "b^2", "=", "c^2", font_size=40)
        eq_sym[0].set_color(BLUE_C); eq_sym[2].set_color(GREEN_C); eq_sym[4].set_color(RED_C)
        eq_num = MathTex("3^2", "+", "4^2", "=", "5^2", font_size=40)
        eq_num[0].set_color(BLUE_C); eq_num[2].set_color(GREEN_C); eq_num[4].set_color(RED_C)
        eq_exp = MathTex("9", "+", "16", "=", "25", font_size=40)
        eq_exp[0].set_color(BLUE_C); eq_exp[2].set_color(GREEN_C); eq_exp[4].set_color(RED_C)
        eq_block = VGroup(eq_sym, eq_num, eq_exp).arrange(DOWN, buff=0.32)
        eq_block.move_to(RIGHT * 5.0 + UP * 1.6)

        # ── Triangle ──────────────────────────────────────────────────
        A = LEFT * 1.5 + DOWN * 1.2
        B = A + UP    * 3 * S
        C = A + RIGHT * 4 * S
        triangle   = Polygon(A, B, C, color=WHITE, stroke_width=2.5)
        right_mark = RightAngle(Line(A, B), Line(A, C),
                                length=0.15, quadrant=(1, 1), color=WHITE)
        lbl_a = MathTex("a{=}3", color=BLUE_C,  font_size=28) \
                    .move_to(Line(A, B).get_center() + LEFT * 0.32)
        lbl_b = MathTex("b{=}4", color=GREEN_C, font_size=28) \
                    .move_to(Line(A, C).get_center() + DOWN * 0.30)
        lbl_c = MathTex("c{=}5", color=RED_C,   font_size=28) \
                    .move_to(Line(B, C).get_center() + RIGHT * 0.36 + UP * 0.22)

        # ── Hypotenuse geometry ────────────────────────────────────────
        hyp_vec   = C - B
        unit_hyp  = hyp_vec / np.linalg.norm(hyp_vec)
        unit_norm = rotate_vector(unit_hyp, 90 * DEGREES)
        hyp_angle = np.arctan2(hyp_vec[1], hyp_vec[0])

        # ── 3×3 blue square — SOLID (no internal grid lines) ──────────
        solid_a = Rectangle(
            width=3 * S, height=3 * S,
            fill_color=BLUE_C, fill_opacity=0.55,
            color=BLUE_C, stroke_width=SW_BORDER
        )
        solid_a.move_to(np.array([A[0] - solid_a.width / 2, (A[1] + B[1]) / 2, 0]))
        lbl_a2 = MathTex("a^2{=}9", color=BLUE_C, font_size=24).next_to(solid_a, UP, buff=0.10)

        # ── 4×4 green square — SOLID (no internal grid lines) ─────────
        solid_b = Rectangle(
            width=4 * S, height=4 * S,
            fill_color=GREEN_C, fill_opacity=0.55,
            color=GREEN_C, stroke_width=SW_BORDER
        )
        solid_b.move_to(np.array([(A[0] + C[0]) / 2, A[1] - solid_b.height / 2, 0]))
        lbl_b2 = MathTex("b^2{=}16", color=GREEN_C, font_size=24).next_to(solid_b, DOWN, buff=0.10)

        # ── 3×3 blue grid (revealed later) ───────────────────────────
        grid_a = VGroup(*[
            Square(side_length=S, fill_color=BLUE_C, fill_opacity=0.55,
                   color=BLUE_C, stroke_width=SW_BLOCK)
            for _ in range(9)
        ]).arrange_in_grid(rows=3, buff=0)
        grid_a.move_to(solid_a.get_center())
        border_a = SurroundingRectangle(grid_a, color=BLUE_C, stroke_width=SW_BORDER, buff=0)

        # ── 4×4 green grid (revealed later) ──────────────────────────
        grid_b = VGroup(*[
            Square(side_length=S, fill_color=GREEN_C, fill_opacity=0.55,
                   color=GREEN_C, stroke_width=SW_BLOCK)
            for _ in range(16)
        ]).arrange_in_grid(rows=4, buff=0)
        grid_b.move_to(solid_b.get_center())
        border_b = SurroundingRectangle(grid_b, color=GREEN_C, stroke_width=SW_BORDER, buff=0)

        # ── 5×5 red square — SOLID first, grid revealed later ─────────
        red_center = None
        # Compute center same way as target_blocks
        target_blocks = VGroup()
        for row in range(5):
            for col in range(5):
                pos = (B
                       + unit_hyp  * (col + 0.5) * S
                       + unit_norm * (row + 0.5) * S)
                sq = Square(side_length=S,
                            color=RED_C, fill_color=RED_C, fill_opacity=0,
                            stroke_width=SW_BLOCK)
                sq.rotate(hyp_angle)
                sq.move_to(pos)
                target_blocks.add(sq)

        red_sq_center = target_blocks.get_center()

        # Solid red square (shown first)
        solid_c = Square(side_length=5 * S,
                         fill_color=RED_C, fill_opacity=0.3,
                         color=RED_C, stroke_width=SW_BORDER)
        solid_c.rotate(hyp_angle)
        solid_c.move_to(red_sq_center)

        # Border for red square (the outline used throughout)
        border_c = Square(side_length=5 * S, color=RED_C, stroke_width=SW_BORDER)
        border_c.rotate(hyp_angle)
        border_c.move_to(red_sq_center)

        # c² label
        c2_label_pos = (red_sq_center
                        + unit_norm * (2.5 * S)
                        + unit_norm * 0.50)
        lbl_c2 = MathTex("c^2{=}25", color=RED_C, font_size=24)
        lbl_c2.move_to(c2_label_pos)

        # ── Dramatic outline (white, draws around the square) ─────────
        glow1 = Square(side_length=5 * S + 0.12, color=WHITE, stroke_width=4.5)
        glow1.rotate(hyp_angle)
        glow1.move_to(red_sq_center)
        glow2 = Square(side_length=5 * S + 0.26, color=WHITE, stroke_width=2.0,
                       stroke_opacity=0.4)
        glow2.rotate(hyp_angle)
        glow2.move_to(red_sq_center)

        # ══════════════════════════════════════════════════════════════
        # ANIMATION
        # ══════════════════════════════════════════════════════════════

        # 1. Title
        self.play(Write(title), Create(underline), run_time=0.9)
        self.wait(0.2)

        # 2. Triangle
        self.play(Create(triangle), Create(right_mark), run_time=0.8)
        self.play(
            LaggedStart(Write(lbl_a), Write(lbl_b), Write(lbl_c), lag_ratio=0.3),
            run_time=0.8
        )
        self.wait(0.2)

        # 3. Blue solid square (no grid lines yet)
        self.play(FadeIn(solid_a), run_time=0.7)
        self.play(Write(lbl_a2), run_time=0.4)
        self.wait(0.15)

        # 4. Green solid square (no grid lines yet)
        self.play(FadeIn(solid_b), run_time=0.7)
        self.play(Write(lbl_b2), run_time=0.4)
        self.wait(0.15)

        # 5. Symbolic equation
        self.play(Write(eq_sym), run_time=0.9)
        self.wait(0.3)

        # 6. Red solid square revealed (big dramatic moment — no grid yet)
        self.play(
            Create(solid_c),
            run_time=1.0
        )
        self.play(Write(lbl_c2), run_time=0.4)
        self.wait(0.3)

        # 7. Reveal grid divisions on all three squares
        # Blue: swap solid for grid
        self.play(
            FadeOut(solid_a),
            run_time=0.2
        )
        self.play(
            LaggedStartMap(FadeIn, grid_a, lag_ratio=0.07, run_time=1.0),
            Create(border_a, run_time=0.3),
        )
        # Green: swap solid for grid
        self.play(
            FadeOut(solid_b),
            run_time=0.2
        )
        self.play(
            LaggedStartMap(FadeIn, grid_b, lag_ratio=0.05, run_time=1.2),
            Create(border_b, run_time=0.3),
        )
        # Red: swap solid for empty slot grid + border
        self.play(
            FadeOut(solid_c),
            run_time=0.3
        )
        self.play(
            Create(border_c),
            LaggedStartMap(Create, target_blocks, lag_ratio=0.02, run_time=1.2),
        )
        self.wait(0.3)

        # 9. Numeric + expanded equations
        self.play(Write(eq_num), run_time=0.8)
        self.wait(0.2)
        self.play(Write(eq_exp), run_time=0.8)
        self.wait(0.4)

        # 10. Block transfer
        travel_a = grid_a.copy()
        travel_b = grid_b.copy()
        self.add(travel_a, travel_b)
        self.play(
            FadeOut(grid_a), FadeOut(border_a), FadeOut(lbl_a2),
            FadeOut(grid_b), FadeOut(border_b), FadeOut(lbl_b2),
            run_time=0.3
        )
        self.play(
            AnimationGroup(*[
                travel_a[i].animate
                    .move_to(target_blocks[i].get_center())
                    .rotate(hyp_angle)
                    .set_color(RED_C).set_fill(RED_C, opacity=0.6)
                for i in range(9)
            ], lag_ratio=0.07),
            run_time=2.6
        )
        self.play(
            AnimationGroup(*[
                travel_b[i].animate
                    .move_to(target_blocks[i + 9].get_center())
                    .rotate(hyp_angle)
                    .set_color(RED_C).set_fill(RED_C, opacity=0.6)
                for i in range(16)
            ], lag_ratio=0.05),
            run_time=3.0
        )

        # 11. Border snaps to red, then dramatic white outline glow
        self.play(
            border_c.animate.set_color(RED_C).set_stroke(width=3),
            run_time=0.3
        )
        self.play(Create(glow1), run_time=1.0)
        self.play(FadeIn(glow2), run_time=0.4)
        self.play(
            glow1.animate.set_stroke(width=7, opacity=1.0),
            glow2.animate.set_stroke(width=3, opacity=0.7),
            run_time=0.35
        )
        self.play(
            glow1.animate.set_stroke(width=4, opacity=0.8),
            glow2.animate.set_stroke(width=1.5, opacity=0.3),
            run_time=0.35
        )
        self.play(
            glow1.animate.set_stroke(width=7, opacity=1.0),
            glow2.animate.set_stroke(width=3, opacity=0.7),
            run_time=0.35
        )
        self.play(
            glow1.animate.set_stroke(width=4, opacity=0.8),
            glow2.animate.set_stroke(width=1.5, opacity=0.3),
            run_time=0.35
        )

        # 12. Flash equations
        self.play(
            Indicate(eq_sym, scale_factor=1.10, color=WHITE),
            Indicate(eq_num, scale_factor=1.10, color=WHITE),
            Indicate(eq_exp, scale_factor=1.10, color=WHITE),
            Indicate(title,  scale_factor=1.04, color=WHITE),
            run_time=1.3
        )
        self.wait(2)