"""Score public examples offline. Preserve the original model output separately."""
import argparse
import json
from pathlib import Path
import re
import unicodedata
from summary import DATA, records, read


def strict(obj):
    result = dict(obj)
    if len(result) != len(obj):
        raise ValueError("一行 JSON 中存在重复字段")
    return result


def invalid_number(value):
    raise ValueError("数值应为标准 JSON 数值")


def submissions(path, expected):
    found = {}
    for n, line in enumerate(path.read_text("utf-8-sig").splitlines(), 1):
        if not line.strip():
            continue
        row = json.loads(line, object_pairs_hook=strict, parse_constant=invalid_number)
        if not isinstance(row, dict) or set(row) not in ({"id", "answer"}, {"id", "error"}):
            raise ValueError(f"第 {n} 行需要 id 和 answer 或 error")
        key = row["id"]
        if not isinstance(key, str) or key not in expected or key in found:
            raise ValueError(f"第 {n} 行题号重复，或不属于该公开计分卷")
        if "error" in row and not (isinstance(row["error"], str) and row["error"].strip()):
            raise ValueError(f"第 {n} 行的 error 应为非空字符串")
        found[key] = row
    return found


def normalize(value):
    return "".join(unicodedata.normalize("NFKC", value).split())


def check(condition):
    if not condition:
        raise ValueError("作答格式无效")


def ratio(n, d):
    return round(n / d, 8) if d else None


def grade(task, answer, reference, question=None):
    check(isinstance(answer, str) and 0 < len(answer.strip()) <= 120)
    value = normalize(answer)
    expected = {normalize(s) for s in reference["accepted"]}
    if question is not None:
        inputs = question["input"]
        for field in ("作答范围", "备选", "实录方案"):
            if field in inputs:
                # 实录方案以地点代号为键，其余两项直接列出可选值。
                check(value in {normalize(option) for option in inputs[field]})
        prompt = question["prompt"]
        if "只答阿拉伯数字" in prompt:
            check(re.fullmatch(r"[0-9]+", value))
            return int(value) in {int(s) for s in expected}, None
        if "请写原文两字" in prompt:
            check(len(value) == 2)
        if "按“第几虚”或“第几实”答" in prompt:
            check(re.fullmatch(r"第(?:[0-9]+|[〇零一二三四五六七八九十百千万萬两兩]+)[虚虛实實]", value))
    return value in expected, None


def extra_metrics(rows, n, task):
    return {}


def score(task, path):
    keys = read(DATA / task / "practice-key.json")
    questions = {q["id"]: q for q in records(DATA / task / "development.jsonl")}
    answers = submissions(path, keys)
    totals = dict(correct=0, wrong=0, abstain=0, invalid=0, error=0, missing=0)
    metrics = []
    for ident, reference in keys.items():
        if ident not in answers:
            totals["missing"] += 1
            continue
        row = answers[ident]
        if "error" in row:
            totals["error"] += 1
            continue
        if row["answer"] is None:
            totals["abstain"] += 1
            continue
        try:
            correct, result = grade(task, row["answer"], reference, questions[ident])
        except ValueError:
            totals["invalid"] += 1
            continue
        totals["correct" if correct else "wrong"] += 1
        metrics.append(result)
    n = len(keys)
    valid = totals["correct"] + totals["wrong"]
    return dict(task=task, scope="public_replay", n=n, valid=valid, counts=totals,
                coverage=ratio(valid, n), exact_all=ratio(totals["correct"], n),
                exact_answered=ratio(totals["correct"], valid), **extra_metrics(metrics, n, task))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=["practice", "knowledge"])
    parser.add_argument("answers", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    try:
        text = json.dumps(score(args.task, args.answers), ensure_ascii=False, indent=2)
        if args.out:
            with args.out.open("x", encoding="utf-8", newline="\n") as dst:
                dst.write(text + "\n")
        else:
            print(text)
    except (KeyError, OSError, TypeError, ValueError) as exc:
        parser.error(str(exc))
