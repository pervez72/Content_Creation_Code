from manim import *

class SigmoidLogistic(Scene):
    def construct(self):
        # Title
        title = Tex("Sigmoid Function in Logistic Regression").to_edge(UP)
        self.play(Write(title))

        # Create a simple horizontal line to represent input space
        input_line = Line(LEFT*5, RIGHT*5, color=WHITE)
        input_label = Tex("Input Feature (x)").next_to(input_line, DOWN)
        self.play(Create(input_line), Write(input_label))
        
        # Draw output probability scale (0 to 1)
        prob_scale = Line(UP*3, DOWN*3, color=WHITE).shift(RIGHT*6)
        prob_label = Tex("Probability").next_to(prob_scale, UP)
        self.play(Create(prob_scale), Write(prob_label))

        # Sigmoid curve represented as points connecting input to probability
        def sigmoid(x):
            return 1 / (1 + np.exp(-x))
        
        dots = VGroup()
        for x in np.linspace(-5,5,50):
            prob = sigmoid(x)
            dot = Dot(point=input_line.point_from_proportion((x+5)/10) + RIGHT*6*(prob-0.5) + UP*3*prob-1.5, color=YELLOW)
            dots.add(dot)
        
        self.play(LaggedStartMap(FadeIn, dots, lag_ratio=0.05))
        
        # Add moving explanation dot
        moving_dot = Dot(color=RED)
        dot_tracker = ValueTracker(-5)
        dot_path = always_redraw(lambda: moving_dot.move_to(
            input_line.point_from_proportion((dot_tracker.get_value()+5)/10) + 
            RIGHT*6*(sigmoid(dot_tracker.get_value())-0.5) + UP*3*sigmoid(dot_tracker.get_value())-1.5
        ))
        self.add(dot_path)

        # Animate the dot along the sigmoid mapping
        self.play(dot_tracker.animate.set_value(5), run_time=8, rate_func=linear)

        # Optional: label the 0 and 1 classes
        class_0 = Tex("Class 0").next_to(prob_scale.get_bottom(), DOWN)
        class_1 = Tex("Class 1").next_to(prob_scale.get_top(), UP)
        self.play(Write(class_0), Write(class_1))
        
        self.wait(2)