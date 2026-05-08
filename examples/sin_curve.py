from manim import *

class SinCurve(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-2, 2, 0.5],
            x_length=10,
            y_length=5,
        ).add_coordinates()
        labels = axes.get_axis_labels(x_label="x", y_label="y")
        curve = axes.plot(lambda x: np.sin(x), color=BLUE)
        self.play(Create(axes), Write(labels))
        self.play(Create(curve), run_time=2)
        self.wait()
