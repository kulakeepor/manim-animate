# Manim Animate - Claude Code Skill

用 manim 生成数学动画视频的 Claude Code Skill。描述你想要的动画效果，自动编写代码、渲染视频、输出到桌面。

## 功能

- 自然语言描述 → manim 动画视频
- 支持几何图形、函数曲线、数学公式、变形动画等
- 自动环境检测和安装
- 输出 MP4 到桌面

## 安装

### 方式一：直接复制（推荐）

```bash
mkdir -p ~/.claude/skills/manim-animate
cp SKILL.md ~/.claude/skills/manim-animate/
```

### 方式二：42plugin 安装

```bash
42plugin install kulakeepor/manim-animate
```

### 方式三：git clone

```bash
git clone https://github.com/kulakeepor/manim-animate.git
cp manim-animate/SKILL.md ~/.claude/skills/manim-animate/
```

## 环境准备

需要 conda 环境（macOS）：

```bash
conda create -n manim python=3.12 -y
~/miniconda3/envs/manim/bin/pip install manim
~/miniconda3/envs/manim/bin/pip uninstall pycairo -y
conda install -n manim -c conda-forge pycairo -y
```

## 使用示例

在 Claude Code 中直接说：

- "画一个圆变成正方形的动画"
- "展示 sin(x) 函数的绘制过程"
- "演示勾股定理"
- "做个抛物线运动的动画"
- "展示矩阵乘法过程"

## 目录结构

```
.
├── SKILL.md      # Skill 定义文件（核心）
├── README.md     # 说明文档
└── examples/     # 示例脚本
    ├── circle_to_square.py
    ├── sin_curve.py
    └── tracing_point.py
```

## 示例

### 圆变正方形

```python
from manim import *

class CircleToSquare(Scene):
    def construct(self):
        circle = Circle(radius=2, color=BLUE)
        square = Square(side_length=2, color=RED)
        self.play(Create(circle))
        self.wait(0.5)
        self.play(Transform(circle, square))
        self.wait()
```

### sin(x) 曲线绘制

```python
from manim import *

class SinCurve(Scene):
    def construct(self):
        axes = Axes(x_range=[-4, 4, 1], y_range=[-2, 2, 0.5],
                     x_length=10, y_length=5).add_coordinates()
        curve = axes.plot(lambda x: np.sin(x), color=BLUE)
        self.play(Create(axes))
        self.play(Create(curve), run_time=2)
        self.wait()
```

## License

MIT
