# M1 · Which patch tells two circuits apart?

**哪一次替换能分清两条回路？**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#M1) · Python 3.12 · Standard library · 标准库

档案馆添了一张卡。它既封存，又缺少年份。序言里的两条打分规则终于给出了不同的答案。现在把题目出得更难些。假如已经问遍了所有可能的输入，两种解释还是每次都答得一样呢？

The archivist finds a fourth card. The file is sealed and the year is missing. At last the two rules in the preface disagree. Now consider a harder case. You have tried every possible input and two candidate circuits still agree on every score.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO change`。只用供体的第一条路径替换接收样本的第一条路径，再求总输出的变化量。 将 `todo("change")` 替换为你的表达式。

Find `# TODO change` in `lab.py`. Replace the recipient’s first path with the donor’s first path and compute the change in the sum. Replace `todo("change")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

哪一个输入最能区分两种回路？

Which input separates the two circuits?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
