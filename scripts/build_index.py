"""Rebuilds all.json: every lesson in daily/, oldest first.

The app reads all.json to list past chapters in "주제별 따라 말하기"
and to add their questions to "1분 스피킹". Run after adding a lesson.
"""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
lessons = [
    json.loads(p.read_text(encoding="utf-8"))
    for p in sorted((root / "daily").glob("*.json"))
]
(root / "all.json").write_text(
    json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n",
    encoding="utf-8",
)
print(f"all.json: {len(lessons)} lessons")
