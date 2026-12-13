# 风水选址与建筑布局的出题与评分方法

[返回 AI 基准集首页](README.md)

| 任务 | 开发 | 测试 | 来源留出 | 合计 |
| --- | ---: | ---: | ---: | ---: |
| 实际决定与现场复原 0.6.1 | 55 | 38 | 718 | 811 |
| 文献理解与应用 | 15 | 161 | 129 | 305 |

实测题按地点或关联事件分为 173 组。把共享候选地点、来源和地区的材料进一步合并，得到 56 组。知识题涉及 14 个文献家族。全部题面可以下载，**开发卷共 70 题可直接离线判分**。其他答案由主持人分开保管。

原版 0.6.0 的实测卷有 846 题，开发 60、测试 49、来源留出 737。0.6.1 按题面逐项移除 35 道缺少定位、朝向或尺寸线索的题，分卷分别移除 5、11、19 道，保留带周边地形、前期调查记录等可用信息的预测题。[移除题号和理由](data/practice/exclusions.json)

## 怎么测试模型

下载[实测开发卷](data/practice/development.jsonl)或[知识开发卷](data/knowledge/development.jsonl)。每行独立给模型看 `input` 和 `prompt`。有备选项时回答选项原文，数值也按题目要求写成字符串。每题保存一行 JSON，保留 `id`，在 `answer` 中写答案，弃答填 `null`。技术失败用 `error` 替代 `answer`，另存完整原始输出。模型只能读当次题面。

在仓库根目录用 Python 3.11 或更新版本运行。第一条命令核对文件并显示规模，后两条分别评估两种能力。评分不调用其他模型。

```sh
python -X utf8 summary.py
python -X utf8 score.py practice local/answers.jsonl
python -X utf8 score.py knowledge local/knowledge.jsonl
```

评分统一全半角并移除空白，再比对已登记的答案。程序分别报告全卷正确率、有效回答覆盖率和已答正确率，缺答留在全卷分母。评分器拒收重复题号和其他分卷的题号。首答和补答请分开保存。

## 怎样解释结果

历史上的实际决定和根据现场资料还原的布局应分开计分。原版 0.6.0 的 39 个实录选址、迁改和布置决定中，恒选第一项的程序命中 12 个。部分地形朝向题集中在同一地区，题数远多于独立地点组。报告分项时应注明分组、资料年月和可见条件。实测核对的是档案或调查中的决定、布局和朝向。

[0.6.1 实测分项](data/practice/breakdown.json) · [0.6.0 实测分项](data/practice/breakdown-v0.6.0.json) · [0.6.0 实测程序成绩](data/practice/programs.json) · [知识分项](data/knowledge/breakdown.json) · [知识程序对照](data/knowledge/programs.json)

## 沿用的 0.6.0 材料

- 实测卷增加 6 处历史建筑的震后受损等级。题面给出地震和场地条件，按事后文物鉴定记录评分。原表 43 行中有 26 处满足资料要求，主卷只保留与旧题场址足够远的 6 处。它们共享一次地震，按 1 组计算。重建的震前资料有时间差，这项结果只用于历史记录复原。
- 知识卷增加 26 道题，涉及韩国相地、方位民俗、罗盘实物和用法。按题面给出的文本或器物范围判断。全卷共 243 道短答、62 道带备选项的题，理解、辨析、推理和应用分别为 52、78、79 和 96 道。
- [实测程序对照](data/practice/programs.json)按 0.6.0 原版的各项任务分列，`n` 是分母，`answered` 是作答数，`hits` 是命中数。程序可以只回答适用的题。知识卷另列程序成绩，换序试卷只用于一致性分析。所有程序成绩均由固定规则产生。
- 清理后的公开开发卷有 55 道实测、15 道知识。评分时只交开发题号。主卷内的其他题可以独立保存模型作答，标准答案由主持人保管。

## 数据出处

- Xue Q.、Jin X.、Cheng Y.、Yang X. 与 Zhou Y. 的 [CCWAD v3 城市资料](https://doi.org/10.6084/m9.figshare.14112968.v3)，附[原始压缩包](data/open/CCWAD-v3.zip)。
- Norma Camilla Baratta 和 Giulio Magli 的 [Remote Sensing 论文](https://doi.org/10.3390/rs17010161)，附[原始补充材料](data/open/remotesensing-17-00161-s001.zip)。
- 上述两份开放原件按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 保留原包。城市资料用于独立的参照任务。有关城市主轴、城垣网格与图角的附测另行统计。
- 古籍题注明底本。部分转录据中文维基文库和 Kanripo 的[《青囊奥语》](https://github.com/kanripo/KR3g0023)、[《天玉经》](https://github.com/kanripo/KR3g0024)等资料整理。电子转录与衍生内容沿用各来源署名和相同方式共享条款。其他档案、调查与史料参见[来源目录](data/sources.json)及[辅助资料链接](data/source-links.json)。

公开实测卷为 0.6.1，知识卷为 0.6.0。[题量与校验信息](data/catalog.json) · [五术基准集总目录](https://github.com/Han-1413141/five-arts-bench)
