# Experiments & Orchestration Log

[frontier_orchestration.md](/home/jin/home/docs/frontier_orchestration.md) 기준 라운드별 워커 실행·판정 기록.

| 라운드 | 슬롯 (모델 · effort) | 가설 / 관점 | 전 → 후 지표 (또는 핵심 근거) | 판정과 이유 |
| --- | --- | --- | --- | --- |
| R1 | `crawl-astra` (`gpt-6.2-astra` · `high`) | 공개 7페이지 텍스트·이미지·링크 무손실 백업 및 YAML 정형화 | `cd8f0ce`: 7페이지, 214단락, 88이미지(40앨범, 캐러셀 44장), 157링크, `verify_backup.py` `differences=0` | **승격 (main 통합)** — Opus 역방향 대조·Chromium 렌더·40앨범 재구성 모두 원문 손실 0건 |
| R1 | `ref-design-astra` (`gpt-6.2-astra` · `high`) | 7개 연구 기관 실측 + `DESIGN.md` + GPT 히어로 프롬프트 4안 + 내장 `image_gen` 1안·4안 생성 | `f373994` → `6e096e0` → `ca9e83a`: 1안(측량이 멈춘 지형도) 채택, `b598646` 순백 테두리 검증 마스터 반영 | **승격 (main 통합)** — Opus P1 3건 보완 및 1안 160px 가독성 검증 완료 |
| R1 | `gate-sol` (`gpt-6.1-sol` · `high`) | Astro 정적 뼈대 + 프로젝트 로컬 `impeccable` + 기계적 차단 게이트 | `527ff3b` → `bdf7645` + `97182ff`: Opus 우회 반례 `30/30` 차단, 정상 문장 과탐 `0건` | **승격 (main 통합)** — G1–G9 전면 보강 및 반례 100% 차단 실증 |
| R1 | `audit-opus` (`claude-opus-5-5` · `xhigh`) | 라운드 1 3개 worktree 독립 감사 및 반례 31건 실증 | `docs/r1_audit_report.md`: P1 결함 발굴 후 전원 보완 완료 | **채택** |
| R2 | `r2-build-sol` (`gpt-6.1-sol` · `high`) | 전 7경로 Astro 본 구현 + B안 표기 정리 + 자체 호스팅 폰트 + 74개 WebP 최적화 | `35565e4`: 루트 & 서브패스 빌드 `impeccable` 0 + `audit_gate` 7페이지×5폭 0 violations + `test_site.py` PASS + `raw_backup` 노출 0 | **승격 (main 통합)** — 사용자 지시로 Opus 감사 생략, 기계 게이트 + 오케스트레이터 직접 스크린샷 검수 통과 |
