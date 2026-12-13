"""Try the README example offline. No model, network connection or files to create."""
import argparse
import json

from score import grade, invalid_number, strict
from summary import DATA, read, records

EXAMPLE_ID = "P-4C7CD3788BBEB4"


def example():
    directory = DATA / "practice"
    questions = records(directory / "development.jsonl")
    return next(q for q in questions if q["id"] == EXAMPLE_ID)


def show(question):
    print(question["input"]["情境"])
    print(question["prompt"])
    print("可选 " + "、".join(question["input"]["作答范围"]))
    print("答案请用英文双引号括起来。")


def check_one(raw):
    answer = json.loads(raw, object_pairs_hook=strict, parse_constant=invalid_number)
    if answer is None:
        return "弃答"
    question = example()
    key = read(DATA / "practice" / "practice-key.json")[question["id"]]
    correct, details = grade("practice", answer, key, question)
    if details is not None:
        return f"本题的事件 F1 为 {details['event_f1']:.4f}"
    return "与记录一致" if correct else "与记录不一致"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="显示一题。加入 --check 可输入一份回答并当场评分。")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    show(example())
    if args.check:
        try:
            print(check_one(input("只输入 answer 对应的 JSON 值，弃答填 null\n> ")))
        except (EOFError, ValueError) as err:
            parser.error(str(err))
