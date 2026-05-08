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

## 环境检测与安装（关键流程）

**每次使用前必须执行环境检测。** 按以下流程操作：

### Step 1: 检测 manim 是否可用

```bash
# 优先检测 conda 环境
~/miniconda3/envs/manim/bin/python -c "import manim; print(manim.__version__)" 2>/dev/null

# 其次检测系统全局
python3 -c "import manim; print(manim.__version__)" 2>/dev/null
```

如果任一命令输出版本号 → 环境就绪，跳到「工作流程」。

### Step 2: 未安装 → 显示安装指引

如果 Step 1 两个命令都失败，**停止渲染**，向用户输出以下安装指引（根据 OS 选择对应方案）：

先检测 OS：
```bash
uname -s
```

#### macOS（推荐 conda）

```
⚠️ 未检测到 manim 环境。请按以下步骤安装：

1. 安装 miniconda（如已安装跳过）：
   brew install --cask miniconda

2. 创建 manim 环境：
   conda create -n manim python=3.12 -y

3. 安装 manim + 依赖：
   ~/miniconda3/envs/manim/bin/pip install manim
   ~/miniconda3/envs/manim/bin/pip uninstall pycairo -y
   conda install -n manim -c conda-forge pycairo -y

4. 验证安装：
   ~/miniconda3/envs/manim/bin/python -c "import manim; print('✅ manim', manim.__version__)"

安装完成后，重新描述你想要的动画即可。
```

#### Linux（Ubuntu/Debian）

```
⚠️ 未检测到 manim 环境。请按以下步骤安装：

1. 安装系统依赖：
   sudo apt update && sudo apt install -y \
     libcairo2-dev libffi-dev pkg-config python3-dev

2. 安装 manim（推荐 venv）：
   python3 -m venv ~/.venvs/manim
   source ~/.venvs/manim/bin/activate
   pip install manim

3. 验证安装：
   python -c "import manim; print('✅ manim', manim.__version__)"

安装完成后，重新描述你想要的动画即可。
```

#### Windows

```
⚠️ 未检测到 manim 环境。请按以下步骤安装：

1. 安装 Chocolatey（如已安装跳过），管理员 PowerShell 运行：
   Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

2. 安装依赖：
   choco install python cairo

3. 安装 manim：
   pip install manim

4. 验证安装：
   python -c "import manim; print('✅ manim', manim.__version__)"

安装完成后，重新描述你想要的动画即可。
```

### Step 3: 确认 manim 可执行路径

安装完成后，记录使用的 manim 路径，后续渲染都用这个路径：

| 安装方式 | manim 路径 | python 路径 |
|---------|-----------|-------------|
| macOS conda | `~/miniconda3/envs/manim/bin/manim` | `~/miniconda3/envs/manim/bin/python` |
| Linux venv | `~/.venvs/manim/bin/manim` | `~/.venvs/manim/bin/python` |
| 全局安装 | `manim` | `python3` |

## 工作流程

1. **环境检测**: 执行上述检测流程，确认 manim 可用
2. **理解需求**: 从用户描述中提取动画内容
3. **编写代码**: 生成 manim Python 脚本，保存到 `/tmp/manim_<scene>.py`
4. **渲染视频**: 运行 manim 命令
5. **输出结果**: 复制 mp4 到桌面

### 渲染命令

```bash
# 低质量预览（快速）
<manim_path> -pql /tmp/manim_<scene>.py <SceneName>

# 高质量输出（慢）
<manim_path> -pqh /tmp/manim_<scene>.py <SceneName>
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
# macOS
Text("中文", font="PingFang SC", font_size=36)

# Linux
Text("中文", font="Noto Sans CJK SC", font_size=36)

# Windows
Text("中文", font="Microsoft YaHei", font_size=36)
```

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

1. **渲染失败**: 读取 Python 错误，修复代码重新渲染
2. **字体问题**: 按 OS 选择中文字体（见上方字体表）
3. **内存不足**: 降低质量或简化场景
4. **ModuleNotFoundError**: 重新走环境检测流程

## 示例交互

- "画一个圆变成正方形" → Transform 动画
- "展示 sin(x) 绘制过程" → 坐标轴 + Create 曲线
- "演示勾股定理" → 几何图形 + 数学公式
- "做个抛物线运动" → 跟踪点 + 曲线路径
- "展示矩阵乘法" → MathTex + 变换动画
