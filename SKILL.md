---
name: manim-animate
description: 用 manim 生成数学动画视频。用户描述动画效果，自动编写代码、渲染视频、输出到桌面。
---

# Manim 动画生成器

将用户的自然语言描述转化为 manim 动画视频。

## 用户意图

用户想生成数学/几何动画视频。

## 触发词

- "画一个...动画"、"做个动画"
- "用 manim 生成..."
- "展示...过程"、"演示...变化"
- "动画演示"、"可视化"

## 环境要求

- Conda env: `manim`（Python 3.12）
- 可执行文件: `~/miniconda3/envs/manim/bin/manim`
- 检查命令: `~/miniconda3/envs/manim/bin/python -c "import manim; print(manim.__version__)"`

如果环境不存在，创建：
```bash
conda create -n manim python=3.12 -y
~/miniconda3/envs/manim/bin/pip install manim
~/miniconda3/envs/manim/bin/pip uninstall pycairo -y
conda install -n manim -c conda-forge pycairo -y
```

## 工作流程

1. **理解需求**: 从用户描述中提取动画内容
2. **编写代码**: 生成 manim Python 脚本，保存到 `/tmp/manim_<scene>.py`
3. **渲染视频**: 运行 manim 命令
4. **输出结果**: 复制 mp4 到桌面

### 渲染命令

```bash
# 低质量预览（快速）
~/miniconda3/envs/manim/bin/manim -pql /tmp/manim_<scene>.py <SceneName>

# 高质量输出（慢）
~/miniconda3/envs/manim/bin/manim -pqh /tmp/manim_<scene>.py <SceneName>
```

参数说明：
- `-p`: 预览（完成后打开）
- `-q`: quality，`l`=低（480p15），`m`=中（720p30），`h`=高（1080p60）
- 默认用 `-pql` 快速预览

### 输出路径

- manim 输出: `~/media/videos/<script_name>/<quality>/` 或 `/tmp/media/videos/...`
- 最终复制到: `~/Desktop/<SceneName>.mp4`

## 代码模板

### 基础模板

```python
from manim import *

class MyScene(Scene):
    def construct(self):
        # 在这里写动画逻辑
        pass
```

### 常用元素速查

| 需求 | 代码 |
|------|------|
| 圆形 | `Circle(radius=2, color=BLUE)` |
| 正方形 | `Square(side_length=2, color=RED)` |
| 文字 | `Text("hello", font_size=36)` |
| 数学公式 | `MathTex(r"E=mc^2")` |
| 坐标轴 | `Axes(x_range=[-3,3], y_range=[-2,2])` |
| 函数曲线 | `axes.plot(lambda x: np.sin(x), color=BLUE)` |
| 箭头 | `Arrow(start=LEFT, end=RIGHT)` |
| 数轴 | `NumberLine(x_range=[-5,5])` |
| 坐标点 | `Dot(axes.c2p(x, y))` |

### 常用动画速查

| 动画 | 代码 |
|------|------|
| 出现 | `self.play(Create(obj))` |
| 消失 | `self.play(FadeOut(obj))` |
| 变形 | `self.play(Transform(obj1, obj2))` |
| 移动 | `self.play(obj.animate.shift(RIGHT*2))` |
| 旋转 | `self.play(obj.animate.rotate(PI/4))` |
| 缩放 | `self.play(obj.animate.scale(2))` |
| 改颜色 | `self.play(obj.animate.set_color(RED))` |
| 绘制曲线 | `self.play(Create(curve), run_time=3)` |
| 等待 | `self.wait(1)` |

### 中文字体支持

```python
Text("中文", font="PingFang SC", font_size=36)
```

macOS 可用中文字体: `PingFang SC`, `STHeiti`, `Songti SC`

### 函数绘制模板

```python
class FunctionPlot(Scene):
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
```

### 动态跟踪点模板

```python
class Tracing(Scene):
    def construct(self):
        axes = Axes(x_range=[-4,4,1], y_range=[-2,2,0.5], x_length=10, y_length=5)
        curve = axes.plot(lambda x: np.sin(x))
        dot = Dot(axes.c2p(-4, np.sin(-4)), color=YELLOW)
        self.add(axes, dot)
        self.play(
            MoveAlongPath(dot, curve),
            run_time=4,
            rate_func=linear
        )
```

## 质量控制

- 默认用 `-pql`（低质量，渲染快）
- 用户要求"高清"/"高质量"时用 `-pqh`
- 用户明确指定质量时按用户要求

## 错误处理

1. 渲染失败：检查 Python 错误，修复代码重新渲染
2. 字体问题：中文用 PingFang SC
3. 内存不足：降低质量或简化场景

## 示例交互

- "画一个圆变成正方形" → Transform 动画
- "展示 sin(x) 绘制过程" → 坐标轴 + Create 曲线
- "演示勾股定理" → 几何图形 + 数学公式
- "做个抛物线运动" → 跟踪点 + 曲线路径
- "展示矩阵乘法" → MathTex + 变换动画
