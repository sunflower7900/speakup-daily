# SpeakUp 오늘의 학습

SpeakUp 앱이 매일 받아 가는 영어 말하기 문장 파일이에요.

- `daily/YYYY-MM-DD.json`: 그날의 문장 8개와 1분 스피킹 질문 1개
- 앱은 `https://raw.githubusercontent.com/<아이디>/speakup-daily/main/daily/<날짜>.json`을 받아 가요.
- 그날 파일이 없으면 앱 안에 들어 있는 문장을 대신 보여 줘요.
- `all.json`: 모든 챕터를 모은 파일이에요. 앱의 "주제별 따라 말하기"와 "1분 스피킹"에 지난 챕터를 쌓아 보여 줄 때 써요. 챕터를 추가한 뒤에는 `python scripts/build_index.py`로 다시 만들어요.

## 파일 형식

```json
{
  "date": "2026-12-06",
  "title": "주말 계획 이야기하기",
  "sentences": [{ "en": "What are you up to this weekend?", "ko": "이번 주말에 뭐 해요?" }],
  "topic": { "question": "What is your perfect weekend like?", "ko": "당신에게 완벽한 주말은 어떤 모습인가요?" }
}
```
