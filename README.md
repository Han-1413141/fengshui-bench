# 风水选址与建筑布局 AI 基准集

给 AI 看当年的勘察条件和候选地点，让它判断历史上最终选择了哪一处。也可以给它周边地形和建筑资料，估计调查登记的朝向。答案取自历史档案或实地查勘记录。

> 一座预选皇陵靠近两座先帝陵，符合原先陪葬同区的意向。放线时发现其中一套朝向正对出水口，还会压到一侧山脚。复测时又发现近穴的水冲破表土，砂砾土和水后捏不成丸。有人主张补筑出水口，也有人认为不宜动工。
>
> 最后开工时沿用这块预选地了吗？从「沿用、另择」中选一个。

<details>
<summary>看选址结果和判分示例</summary>

档案记录的结果是 **另择**。模型要交选项原文。评分文件中，这一题写成一行。

```json
{"id":"P-4C7CD3788BBEB4","answer":"另择"}
```

[查看开发卷](data/practice/development.jsonl) · [核对已公开的答案](data/practice/practice-key.json)

</details>

## 试一题

下载仓库，在根目录用 Python 3.11 或更高版本运行。程序会显示上面的题目，输入带英文双引号的选项即可评分。

```sh
python -X utf8 example.py --check
```

## 选一份卷

| 想测什么 | 所有公开题目 | 附答案、可本地评分 |
| --- | --- | --- |
| 据地形和建筑资料判断选址、朝向、布局或震害等级 | [811 道选址与布局题](data/practice/questions.jsonl) | [55 道开发题](data/practice/development.jsonl) |
| 读懂风水文献、辨识罗盘用法和测量条件 | [305 道知识题](data/knowledge/questions.jsonl) | [15 道开发题](data/knowledge/development.jsonl) |

每次只把一道题的 `input` 和 `prompt` 发给模型，按示例保存每题的原始题号和回答。把实测卷的答卷存为 `answers.jsonl` 后运行以下命令。

```sh
python -X utf8 score.py practice answers.jsonl
```

## 怎么读成绩

公开实测卷 0.6.1 有 811 题，来自 173 组地点或相关事件。报告成绩时，选址决定、朝向和宅院布局分别列出。原版 0.6.0 有 846 题，35 道因缺少可约束答案的位置、朝向或尺寸线索退出正式卷。[查看逐题记录](data/practice/exclusions.json)。

6 处历史建筑的震后鉴定案例来自同一次地震，按一组报告。原有程序成绩仍对应 0.6.0 的题集。固定选第一项的程序在原版 39 个选址、迁改和布置决定中答对 12 个。

[评分和分卷指南](GUIDE.md) · [原始开放数据](data/open) · [资料来源](data/sources.json) · [原版程序成绩](data/practice/programs.json) · [五术 AI 基准集总目录](https://github.com/Han-1413141/five-arts-bench)
