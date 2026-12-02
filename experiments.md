# Experiments & Orchestration Log

[frontier_orchestration.md](/home/jin/home/docs/frontier_orchestration.md) 기준 라운드별 워커 실행·판정 기록.

| 라운드 | 슬롯 (모델 · effort) | 가설 / 관점 | 전 → 후 지표 (또는 핵심 근거) | 판정과 이유 |
| --- | --- | --- | --- | --- |
| R1 | `crawl-astra` (`gpt-6.2-astra` · `high`) | 기존 Google Sites 5페이지+`old-link` 텍스트·사진·링크 100% 무손실 수집 및 `src/data/*.yaml` 정형화 | 진행 예정 | 대기 |
| R1 | `ref-design-astra` (`gpt-6.2-astra` · `high`) | Top AI Lab 전 페이지 레퍼런스 해부 + `DESIGN.md` + GPT 히어로 아트워크 문제정의·프롬프트 3~4안 | 진행 예정 | 대기 |
| R1 | `gate-sol` (`gpt-6.1-sol` · `high`) | Astro 정적 뼈대 + `impeccable --scope=project` + 기계적 차단 게이트(`scripts/audit_gate.py`) | 진행 예정 | 대기 |
| R1 | `audit-fable` (`claude-fable-5-2` · `xhigh`) | 수집 누락 대조 + `DESIGN.md`/프롬프트 AI Slop 비평 + `audit_gate.py` 반례 감사 | 진행 예정 | R1 워커 완료 후 착수 |
