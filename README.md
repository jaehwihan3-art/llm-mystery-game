# LLM 추리게임: 외딴 섬 미스터리

외딴 섬 저택에 갇힌 손님이 되어, LLM이 연기하는 다른 손님들과 대화하며 범인을 밝혀내는 웹 추리게임입니다. 설계 배경은 [docs/PRD.md](docs/PRD.md)를 참고하세요.

## 준비물

- Python 3.12 이상
- [uv](https://docs.astral.sh/uv/getting-started/installation/) (Python 패키지 관리 도구)

## 실행 방법

```bash
# 1. 저장소 받기
git clone https://github.com/jaehwihan3-art/llm-mystery-game.git
cd llm-mystery-game

# 2. 의존성 설치 (.venv 가상환경이 자동으로 만들어집니다)
uv sync

# 3. 서버 실행
uv run uvicorn app.main:app --reload
```

서버가 뜨면 브라우저에서 <http://127.0.0.1:8000/health>를 열어 보세요. `{"status":"ok"}`가 보이면 정상입니다. API 문서는 <http://127.0.0.1:8000/docs>에 있습니다.

## 테스트

```bash
uv run pytest
```

## 폴더 구조

| 경로 | 역할 |
| --- | --- |
| `app/engine/` | 게임 엔진과 규칙 (섬 시계, 행동 비용, 판정) |
| `app/llm/` | LLM 연동 (NPC 대사 연기 등) |
| `app/scenario/` | 시나리오 불러오기와 검증 |
| `app/api/` | FastAPI 엔드포인트 |
| `app/main.py` | FastAPI 앱 진입점 |
| `scenarios/` | 시나리오 데이터 파일 |
| `tests/` | pytest 테스트 |
