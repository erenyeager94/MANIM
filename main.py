
from manim import *


class HelloWorld(Scene):

    def construct(self):

        # 1. Background
        self.camera.background_color = "#080B18"

        # 2. Main Heading
        title = Text(
            "HELLO, WORLD!",
            font_size=72,
            weight=BOLD
        )

        title.set_color_by_gradient(
            "#00E5FF",
            "#7B2FFF",
            "#FF3CAC"
        )

        title.move_to(UP * 0.7)

        # 3. Subtitle
        subtitle = Text(
            "WELCOME TO THE WORLD OF PYTHON",
            font_size=22,
            color="#B8C7E0"
        )

        subtitle.next_to(title, DOWN, buff=0.5)

        # 4. Neon Underline
        underline = Line(
            LEFT * 3,
            RIGHT * 3,
            color="#00E5FF"
        )

        underline.set_stroke(width=5)
        underline.next_to(title, DOWN, buff=0.25)

        # 5. Decorative Frame
        frame = SurroundingRectangle(
            title,
            color="#7B2FFF",
            buff=0.3,
            corner_radius=0.2
        )

        frame.set_stroke(width=2)

        # 6. Decorative Circles
        left_circle = Circle(
            radius=0.55,
            color="#00E5FF"
        ).move_to(LEFT * 5 + UP * 0.5)

        right_circle = Circle(
            radius=0.55,
            color="#FF3CAC"
        ).move_to(RIGHT * 5 + UP * 0.5)

        # 7. Floating Particles
        particles = VGroup()

        positions = [
            [-5, 2, 0],
            [-3.5, 2.8, 0],
            [-1.5, -2.5, 0],
            [1.5, 2.7, 0],
            [3.5, -2.5, 0],
            [5, -1.5, 0],
            [-5, -2, 0],
            [4, 2.5, 0],
            [0, 3.2, 0],
            [0, -3, 0],
        ]

        for position in positions:

            dot = Dot(
                point=position,
                radius=0.045,
                color="#00E5FF"
            )

            particles.add(dot)

        # 8. Animation Starts

        self.play(
            FadeIn(
                particles,
                lag_ratio=0.12
            ),
            run_time=1.5
        )

        self.play(
            Create(left_circle),
            Create(right_circle),
            run_time=1
        )

        self.play(
            Write(title),
            run_time=2
        )

        self.play(
            Create(frame),
            run_time=1
        )

        self.play(
            Create(underline),
            FadeIn(subtitle, shift=UP * 0.3),
            run_time=1.5
        )

        # 9. Highlight Main Heading

        self.play(
            Indicate(
                title,
                color="#00E5FF",
                scale_factor=1.08
            ),
            run_time=1.5
        )

        # 10. Final Message

        final_text = Text(
            "YOUR CODING JOURNEY BEGINS HERE!",
            font_size=25,
            color="#FFFFFF"
        )

        final_text.next_to(subtitle, DOWN, buff=0.7)

        self.play(
            FadeIn(
                final_text,
                shift=UP * 0.3
            ),
            run_time=1.5
        )

        self.wait(3)
