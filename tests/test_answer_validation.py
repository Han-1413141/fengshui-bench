import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from example import check_one
from score import score


def score_rows(task, rows):
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "answers.jsonl"
        path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
                        encoding="utf-8")
        return score(task, path)


class AnswerValidation(unittest.TestCase):
    def test_public_choices(self):
        cases = [
            ("practice", "P-50E99DF457F909", "西 南", "东北", "偏南"),
            ("practice", "P-4C7CD3788BBEB4", "另择", "沿用", "西南"),
            ("practice", "P-EE665DB540F1C7", " Ａ ", "Ｂ", "D"),
            ("knowledge", "K-4A9DC391C8CB2A", "厚 实", "留缺", "纳入"),
        ]
        for task, ident, correct, wrong, outside in cases:
            for answer, status in [(correct, "correct"), (wrong, "wrong"),
                                   (outside, "invalid"), ([correct], "invalid")]:
                with self.subTest(ident=ident, answer=answer):
                    result = score_rows(task, [{"id": ident, "answer": answer}])
                    self.assertEqual(result["counts"][status], 1)
                    self.assertEqual(result["counts"]["missing"], result["n"] - 1)
                    valid = int(status != "invalid")
                    self.assertEqual(result["valid"], valid)
                    self.assertEqual(result["coverage"], round(valid / result["n"], 8))
                    self.assertEqual(result["exact_all"], round(int(status == "correct") / result["n"], 8))

    def test_knowledge_short_answers(self):
        cases = [
            ("K-A976294F311E94", "０２ ００", "199", "200工"),
            ("K-810ABBBCDD2733", "第５實", "第四虚", "第五"),
            ("K-CD669DA1FCCA4B", "中 院", "前院", "院"),
            ("K-9D588177A9DE50", "龍尾", "龙首", ["龍尾"]),
        ]
        for ident, correct, wrong, malformed in cases:
            for answer, status in [(correct, "correct"), (wrong, "wrong"), (malformed, "invalid")]:
                with self.subTest(ident=ident, answer=answer):
                    result = score_rows("knowledge", [{"id": ident, "answer": answer}])
                    self.assertEqual(result["counts"][status], 1)
        result = score_rows("knowledge", [{"id": "K-A976294F311E94", "answer": 200}])
        self.assertEqual(result["counts"]["invalid"], 1)

    def test_error_message(self):
        ident = "K-4A9DC391C8CB2A"
        for message in [None, False, 1, [], {}, "", " \t　"]:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, "第 1 行.*error"):
                score_rows("knowledge", [{"id": ident, "error": message}])
        result = score_rows("knowledge", [{"id": ident, "error": "请求超时"}])
        self.assertEqual(result["counts"]["error"], 1)
        self.assertEqual(result["valid"], 0)
        self.assertEqual(result["counts"]["missing"], result["n"] - 1)

    def test_interactive_example(self):
        self.assertEqual(check_one('"另 择"'), "与记录一致")
        self.assertEqual(check_one('"沿用"'), "与记录不一致")
        self.assertEqual(check_one("null"), "弃答")
        for raw in ['"东"', '["另择"]']:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                check_one(raw)
