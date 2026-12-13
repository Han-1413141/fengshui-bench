# 风水选址与建筑朝向 AI 基准集

一处预选皇陵靠近两座先帝陵，符合原先陪葬同区的意向。放线时发现一套朝向正对出水口，复测又发现近穴的水冲破表土，砂砾土加水后捏不成团。有人主张补筑出水口，也有人认为不宜动工。

**最后开工时，沿用这块预选地了吗？** 这道题要在「沿用」和「另择」之间作出选择，再与档案所载的决定核对。

<details>
<summary>查看选址结果与一行有效答卷</summary>

档案记录为 **另择**。这道题提交选项原文。

```json
{"id":"P-4C7CD3788BBEB4","answer":"另择"}
```

[开发题面](data/practice/development.jsonl) · [开发卷答案](data/practice/practice-key.json)

</details>

![实测卷 811 题对应 173 组地点或事件。祠堂朝向题沿八个方位给出三个距离带的相对高程](assets/overview.svg)

[实测题面](data/practice/questions.jsonl) · [文献知识题](data/knowledge/questions.jsonl) · [出卷与计分](GUIDE.md) · [分组统计](data/practice/breakdown.json) · [资料来源](data/sources.json)

## 选址、建筑调查与文献题分别怎样判分

| 问题 | 模型得到的材料 | 判分依据 |
| --- | --- | --- |
| 最后在哪里动工，原方案有没有改变 | 选址过程、约束和候选方案 | 档案中实际执行的决定 |
| 建筑正面朝向哪里，宅院如何布局 | 周边地形、测量值或前期调查 | 现场查勘与建筑记录 |
| 某段文字如何论方位，罗盘怎样读数 | 指定文本、器物说明与测量条件 | 对应版本的原文或器物记录 |

例如[第一道朝向题](data/practice/development.jsonl#L1)给出祠堂周围八个方位的地势。每个方位都分三段，最远到 1,500 米，离中心最近的 180 米不提供数据。模型从八个方向里选一个，预测现场登记的主体正面朝向。无法判断时可以交 `null`。

## 离线试评

下载仓库，在根目录用 Python 3.11 或更新版本运行。试答开头的题目时，只输入 `"另择"` 或 `"沿用"`，保留英文双引号。

```sh
python -X utf8 example.py --check
```

| 题卷 | 全部题面 | 附答案、可本地判分 | 开发题覆盖范围 |
| --- | ---: | ---: | --- |
| 实测 0.6.1 | 811 | [55 题](data/practice/development.jsonl) | 53 道调查朝向题、2 道实际决定题 |
| 知识 0.6.0 | 305 | [15 题](data/knowledge/development.jsonl) | 《宅经》四库本 |

批量评测时只把当题的 `input` 和 `prompt` 交给模型。分别保存两份开发卷的答卷，每题一行 JSON，弃答用 `null`。准备好文件后运行以下命令。

```sh
python -X utf8 score.py practice answers-practice.jsonl
python -X utf8 score.py knowledge answers-knowledge.jsonl
```

## 如何解释成绩

实测卷按地点或关联事件归成 173 组。454 道乡土祭祀点朝向题全部在来源留出卷，6 处历史建筑的震后鉴定来自同一次地震。开发卷只覆盖部分题型，报告时须列明分卷、任务和组数。

原版 0.6.0 有 846 题。新版移除了 35 道缺少定位、朝向或尺寸线索的题目，[逐题记录](data/practice/exclusions.json)保留了原因。[原有程序成绩](data/practice/programs.json)仍按原卷报告，其中恒选第一项的程序在 39 个实际决定中答对 12 个。

[开放数据原包](data/open/) · [题源与许可](GUIDE.md#数据出处与使用条件) · [五术 AI 基准集](https://github.com/Han-1413141/five-arts-bench)
