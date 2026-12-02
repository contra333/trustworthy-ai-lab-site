# Experiments & Orchestration Log

[frontier_orchestration.md](/home/jin/home/docs/frontier_orchestration.md) 기준 라운드별 워커 실행·판정 기록.

| 라운드 | 슬롯 (모델 · effort) | 가설 / 관점 | 전 → 후 지표 (또는 핵심 근거) | 판정과 이유 |
| --- | --- | --- | --- | --- |
| R1 | `crawl-astra` (`gpt-6.2-astra` · `high`) | 공개 7페이지 텍스트·이미지·링크 무손실 백업 및 YAML 정형화 | `cd8f0ce`: 7페이지, 214단락, 88이미지(40앨범, 캐러셀 44장), 157링크, `verify_backup.py` `differences=0` | **승격 (main 통합)** — Opus 역방향 대조·Chromium 렌더·40앨범 재구성 모두 원문 손실 0건 확인 |
| R1 | `ref-design-astra` (`gpt-6.2-astra` · `high`) | 7개 최상위 연구 기관 실측 + `DESIGN.md` + GPT 히어로 아트워크 프롬프트 4안 | `f373994` → 보완 `6e096e0`: D1(Home 누락 3블록), D2(`/publications/`, `/news/archive/`), D3(다중 사진 15앨범 그리드), 1:1 정사각+후처리 프롬프트 개정 | **보완 후 승격 (main 통합)** — Opus P1 3건 + 프롬프트 4대 보강 모두 반영 완료 |
| R1 | `gate-sol` (`gpt-6.1-sol` · `high`) | Astro 정적 뼈대 + 프로젝트 로컬 `impeccable` + 기계적 차단 게이트 | `527ff3b` → 보완 `bdf7645` + 오케스트레이터 인라인 `<script>` 패치: Opus 우회 반례 `9/30 → 30/30` 차단, 정상 문장 과탐 `4건 → 0건`, `npm run build` 5폭 PASS | **보완 후 승격 (main 통합)** — G1–G9 전면 보강 및 Opus 실제 반례 30/30 차단 실증 |
| R1 | `audit-opus` (`claude-opus-5-5` · `xhigh`, `fable-5-2` 크레딧 한도 대체) | 3개 worktree 독립 감사 및 우회/과탐 반례 31건 실증 | `docs/r1_audit_report.md`: P1 결함(게이트 G1–G9, 설계 D1–D3, 프롬프트 4대 보강) 발굴 | **채택** — 모든 P1 근거를 원자료/실행으로 입증해 라운드 1 품질을 결정적으로 끌어올림 |
