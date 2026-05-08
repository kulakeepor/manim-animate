from manim import *

class TracingPoint(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-2, 2, 0.5],
            x_length=10,
            y_length=5,
        )
        curve = axes.plot(lambda x: np.sin(x))
        dot = Dot(axes.c2p(-4, np.sin(-4)), color=YELLOW)
        self.add(axes, dot)
        self.play(
            MoveAlongPath(dot, curve),
            run_time=4,
            rate_func=linear,
        )
