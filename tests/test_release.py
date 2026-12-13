import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from summary import check_files, DATA, read, records
from score import score


def answer_for(item):
    if "accepted" in item:
        return item["accepted"][0]
    if "formulas" in item:
        return item["formulas"]
    if "slots" in item:
        return [r[0] for r in item["slots"]]
    return [{"event": r["event"], "age": r["low"]} for r in item["milestones"]]


class PublicRelease(unittest.TestCase):
    def test_forms(self):
        meta = check_files()
        self.assertEqual([s["task"] for s in meta["assessments"]], ["practice", "knowledge"])
        self.assertIn("AI 基准集", meta["name"])
        for row in meta["assessments"]:
            d = DATA / row["task"]
            qs = records(d / "questions.jsonl")
            ids = {r["id"] for r in qs}
            keys = read(d / "practice-key.json")
            self.assertEqual(row["study_count"], sum(row["splits"].values()))
            self.assertEqual(row["distributed_questions"], len(qs))
            self.assertEqual(row["public_replay"], len(keys))
            self.assertEqual(len(qs), len(ids))
            self.assertLessEqual(keys.keys(), ids)
            if (d / "development.jsonl").exists():
                dev = records(d / "development.jsonl")
                self.assertEqual(dev, [r for r in qs if r["id"] in keys])
            for q in qs:
                self.assertFalse({"solution", "answer", "true", "source", "identity", "label"}.intersection(q))
                for image in q.get("images", []):
                    path = (d / image).resolve()
                    self.assertTrue(path.is_relative_to(d) and path.is_file())

    def test_practice_exclusions(self):
        folder = DATA / "practice"
        row = check_files()["assessments"][0]
        historical = row["historical_study"]
        manifest = read(folder / "exclusions.json")
        self.assertEqual(manifest["previous_version"], historical["version"])
        self.assertEqual(manifest["version"], row["version"])
        excluded = {item["id"] for item in manifest["excluded"]}
        self.assertEqual(len(excluded), len(manifest["excluded"]))
        self.assertTrue(excluded.isdisjoint(q["id"] for q in records(folder / "questions.jsonl")))
        self.assertTrue(excluded.isdisjoint(read(folder / "practice-key.json")))
        self.assertEqual(row["study_count"] + len(excluded), historical["study_count"])
        for split, count in row["splits"].items():
            withheld = sum(item["split"] == split for item in manifest["excluded"])
            self.assertEqual(count + withheld, historical["splits"][split])
            current = sum(part["count"] for part in read(folder / "breakdown.json")
                          if part["split"] == split)
            self.assertEqual(current, count)

    def test_score(self):
        for task in ("practice", "knowledge"):
            references = read(DATA / task / "practice-key.json")
            submissions = [json.dumps(dict(id=key, answer=answer_for(ref))) + "\n"
                           for key, ref in references.items()]
            with TemporaryDirectory() as tmp:
                f = Path(tmp) / "replay.jsonl"
                f.write_text("".join(reversed(submissions)), encoding="utf8")
                metric = score(task, f)
                self.assertEqual(metric["exact_all"], 1)
                f.write_text(submissions[0], encoding="utf8")
                self.assertEqual(score(task, f)["counts"]["missing"], len(references)-1)
                f.write_text("", encoding="utf8")
                self.assertIsNone(score(task, f)["exact_answered"])
                f.write_text(submissions[0]*2, encoding="utf8")
                with self.assertRaises(ValueError):
                    score(task, f)
                f.write_text('{"id":"unknown","answer":null}\n', encoding="utf8")
                with self.assertRaises(ValueError):
                    score(task, f)

    def test_invalid_and_abstain(self):
        for task in ("practice", "knowledge"):
            keys = list(read(DATA / task / "practice-key.json"))
            with TemporaryDirectory() as tmp:
                f = Path(tmp) / "input.jsonl"
                f.write_text(json.dumps(dict(id=keys[0], answer=None)) + "\n"
                             + json.dumps(dict(id=keys[1], answer=True)) + "\n", encoding="utf8")
                result = score(task, f)
                self.assertEqual(result["valid"], 0)
                self.assertEqual(result["counts"]["abstain"], 1)
                self.assertEqual(result["counts"]["invalid"], 1)


if __name__ == "__main__":
    unittest.main()
