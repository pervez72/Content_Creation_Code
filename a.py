from manim import *

# Detailed step-by-step Manim scene for solving an Exact Differential Equation
# Technical terms (Math) remain in English; short explanatory notes are in Bangla-English.

class ExactDifferentialEquationStepByStep(Scene):
    def construct(self):
        # Title
        title = Title("Exact Differential Equation — Step-by-step Solution")
        self.play(Write(title))
        self.wait(0.6)

        # General form (top)
        eq_general = MathTex("M(x,y)\,dx + N(x,y)\,dy = 0", font_size=54)
        eq_general.to_edge(UP)
        self.play(Write(eq_general))
        self.wait(0.4)

        # Example: concrete equation
        example = MathTex("(2xy + 3)\,dx + (x^2 + 4y)\,dy = 0", font_size=48)
        example.next_to(eq_general, DOWN, buff=0.8)
        self.play(Write(example))
        self.wait(0.6)

        # Step 1: Identify M and N (with short Bangla note)
        M_text = MathTex("M(x,y)=2xy+3", font_size=36)
        N_text = MathTex("N(x,y)=x^2+4y", font_size=36)
        M_text.next_to(example, DOWN, LEFT, buff=0.8)
        note1 = Text("Step 1: Identify M and N — (M,N বের করুন)", font_size=30)
        note1.next_to(M_text, DOWN, buff=0.6)
        self.play(FadeIn(M_text), FadeIn(N_text), Write(note1))
        self.wait(1.0)

        # Step 2: Test exactness — compute partial derivatives
        step2 = Text("Step 2: Test exactness — check ∂M/∂y = ∂N/∂x", font_size=30)
        step2.to_edge(DOWN)
        self.play(Write(step2))
        self.wait(0.4)

        dM_dy = MathTex("\frac{\partial M}{\partial y} = 2x", font_size=36)
        dN_dx = MathTex("\frac{\partial N}{\partial x} = 2x", font_size=36)
        dM_dy.next_to(M_text, DOWN, buff=0.8)
        dN_dx.next_to(N_text, DOWN, buff=0.8)
        self.play(Write(dM_dy))
        self.play(Write(dN_dx))
        self.wait(0.6)

        # Conclusion: exact
        exact_note = Text("Conclusion: Exact (কারণ ∂M/∂y = ∂N/∂x = 2x)", font_size=28)
        exact_note.next_to(step2, UP, buff=0.2).to_edge(UP)
        self.play(FadeIn(exact_note))
        self.wait(0.8)

        # Step 3: Integrate M wrt x to get phi(x,y)
        step3 = Text("Step 3: Integrate M(x,y) w.r.t x:\ φ(x,y)=∫M dx + h(y)", font_size=30)
        step3.to_edge(DOWN)
        self.play(ReplacementTransform(step2, step3))
        self.wait(0.4)

        # Show integration operation step-by-step
        integrand = MathTex("\int (2xy + 3)\,dx", font_size=40)
        integrand.next_to(example, DOWN, buff=1.0)
        self.play(Write(integrand))
        self.wait(0.6)

        # Transform integral to result (showing how x^2 y arises)
        result_phi = MathTex("= x^2 y + 3x + h(y)", font_size=40)
        result_phi.next_to(integrand, RIGHT, buff=0.6)
        self.play(TransformMatchingTex(integrand, result_phi))
        self.wait(0.8)

        # Compose phi display
        phi = MathTex("\phi(x,y) = x^2 y + 3x + h(y)", font_size=40)
        phi.next_to(integrand, DOWN, buff=0.8)
        self.play(Write(phi))
        self.wait(0.8)

        # Step 4: Differentiate phi wrt y and equate to N(x,y)
        step4 = Text("Step 4: Compute ∂φ/∂y and equate to N(x,y)", font_size=30)
        step4.to_edge(DOWN)
        self.play(ReplacementTransform(step3, step4))
        self.wait(0.4)

        phi_y = MathTex("\frac{\partial \phi}{\partial y} = x^2 + h'(y)", font_size=40)
        phi_y.next_to(phi, DOWN, buff=0.6)
        self.play(Write(phi_y))
        self.wait(0.6)

        N_again = MathTex("N(x,y) = x^2 + 4y", font_size=36)
        N_again.next_to(phi_y, DOWN, buff=0.6)
        self.play(Write(N_again))
        self.wait(0.6)

        # Equate and isolate h'(y)
        equate = MathTex("x^2 + h'(y) = x^2 + 4y", font_size=36)
        equate.next_to(N_again, DOWN, buff=0.6)
        self.play(Write(equate))
        self.wait(0.6)

        hprime = MathTex("\Rightarrow\; h'(y) = 4y", font_size=36)
        hprime.next_to(equate, DOWN, buff=0.4)
        self.play(Write(hprime))
        self.wait(0.6)

        # Step 5: Integrate h'(y)
        step5 = Text("Step 5: Integrate h'(y) to get h(y)", font_size=30)
        step5.to_edge(DOWN)
        self.play(ReplacementTransform(step4, step5))
        self.wait(0.4)

        integrate_h = MathTex("h(y) = \int 4y\,dy = 2y^2 + C_1", font_size=36)
        integrate_h.next_to(hprime, DOWN, buff=0.6)
        self.play(Write(integrate_h))
        self.wait(0.8)

        # Put back h(y) into phi and present final result
        phi_final = MathTex("\phi(x,y) = x^2 y + 3x + 2y^2", font_size=44)
        phi_final.to_edge(LEFT).shift(DOWN*0.5)
        self.play(Write(phi_final))
        self.wait(0.6)

        boxed = MathTex("\boxed{x^2 y + 3x + 2y^2 = C}", font_size=48)
        boxed.next_to(phi_final, RIGHT, buff=1.0)
        self.play(Write(boxed))
        self.wait(1.0)

        # Closing note
        closing = Text("Note: If not exact, try Integrating Factor (IF) — function of x or y.", font_size=28)
        closing.to_edge(DOWN)
        self.play(Write(closing))
        self.wait(1.0)

        # Clean exit
        self.play(FadeOut(VGroup(example, M_text, N_text, dM_dy, dN_dx, exact_note,
                                integrand, result_phi, phi, phi_y, N_again, equate,
                                hprime, integrate_h, phi_final, boxed, closing, title)))
        self.wait(0.3)

# Render with: manim -pql filename.py ExactDifferentialEquationStepByStep