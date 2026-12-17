# 02 · What an attention head reads and writes

**注意力头的读取与写入**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#02) · Python 3.12 · Standard library · 标准库

对「年份」的注意力始终是 50%。只改一个矩阵，助手就从「有」翻到「无」。哪部分计算改变了？

Attention to Year stays at 50 percent. Change one matrix and the answer flips from Yes to No. Which computation changed?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO a`。把三个已取指数的权重归一化成概率，保留原顺序。 将 `todo("a")` 替换为你的表达式。

Find `# TODO a` in `lab.py`. Normalize the three exponentiated weights into probabilities in their original order. Replace `todo("a")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

手算分差变号时的缩放系数。

Find the scale where the margin changes sign.

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
