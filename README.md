# 风水选址与建筑布局 AI 基准集

给 AI 看一座老宅的格局，让它判断大门开在哪一侧。给它当年的候选地点，让它判断人们最终选了哪一处。两类题分别用实地查勘记录和历史档案来评分。

> 一座传统四合院，两进两护成口字形，加左右过水与外护龙，正面共七开间，前埕外有土埆围墙。
>
> 围墙的入口开在哪里？按宅院记录的方位，从「左侧、中央、右侧、两侧」中选一个。

<details>
<summary>看这座院子的入口和判分示例</summary>

查勘记录写的是 **左侧**。模型要交选项原文。评分文件中，这一题写成一行。

```json
{"id":"P-77C1442C96D82A","answer":"左侧"}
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
| 根据地形、备选地点和建筑资料判断实际选择、朝向或布局 | [846 道选址与布局题](data/practice/questions.jsonl) | [60 道开发题](data/practice/development.jsonl) |
| 读懂风水文献、辨识罗盘用法和测量条件 | [305 道知识题](data/knowledge/questions.jsonl) | [15 道开发题](data/knowledge/development.jsonl) |

本版补入 6 处历史建筑的震后鉴定记录和 26 道有关方位、相地与罗盘实物的知识题。6 处建筑经历了同一次地震。两卷分别报告成绩。

每次只把一道题的 `input` 和 `prompt` 发给模型，按示例保存每题的原始题号和回答。把实测卷的答卷存为 `answers.jsonl` 后运行以下命令。

```sh
python -X utf8 score.py practice answers.jsonl
```

## 怎么读成绩

846 道实测题来自 185 组地点或相关事件。同一地点可以问好几个问题。报告成绩时，选址决定、朝向和宅院布局应分别列出。

例如，在有记录的 39 个选址、迁改和布置决定中，固定选第一项的程序答对 12 个。这个数字只适合与同一批题的答案比较。这里核对的是人们实际怎么选、建筑实际怎么建。

[评分和分卷指南](GUIDE.md) · [原始开放数据](data/open) · [资料来源](data/sources.json) · [程序对照](data/practice/programs.json) · [五术 AI 基准集总目录](https://github.com/Han-1413141/five-arts-bench)
