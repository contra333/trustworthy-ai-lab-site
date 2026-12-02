# Trustworthy AI Lab Website — 작업 규칙

## 불변 경계 (위반 금지)

1. **기존 Google Sites 편집 금지:** `sites.google.com/d/.../edit`는 절대 수정하지 않는다. 공개 URL(`https://sites.google.com/view/hye-young-jung/`) 읽기·수집만 허용한다.
2. **교수님 원문 보존:** 교수님 멘트, 연구 질문, 뉴스, 멤버 정보는 임의로 각색·삭제·창작하지 않는다. 오탈자나 대소문자·링크 표기 불일치는 별도 제안서(`docs/content_cleanup_proposals.md`)에만 기록한다.
3. **운영비 0원 제약:** 유료 호스팅, 상시 백엔드 서버, 유료 API, 유료 웹폰트를 쓰지 않는다. GitHub Pages / Cloudflare Pages 정적 호스팅 100% 호환을 유지한다.
4. **금지 시각·콘텐츠 패턴 (기계적 게이트로 강제):**
   - 밀키한 틴트 배경 (`#F2F6F5`, `#F6F8F7`, `#F5F5F5` 등) 금지 — 순백(`#FFFFFF`) 또는 의도적 고대비 다크(`#111315`)만 사용
   - 카드·박스 왼쪽 컬러 세로 바 (`border-left` ≥ 2px 강조색) 금지
   - 제목 위 둥근 사각형 아이콘 타일, 카드 중첩, 보라색 그라데이션 금지
   - WCAG 명암비 4.5:1 미만의 흐릿한 하단 글자/출처 및 12px 미만 텍스트 금지
   - 공개 산출물에 내부 파일명·로컬 경로 패턴(`/home/`, `/mnt/[a-z]/`, `C:\Users`, `file:///`, `\\wsl`, `/tmp/`, `src/data/`, `raw_backup`, `AGENTS.md`, `STATUS.md`, `experiments.md`, `visual_design`, `palettes/`, `/scratch`, `scratchpad` 등) 노출 금지 *(주의: `"LLM agents"`, `"from scratch"`, `"status"` 같은 일반 연구 영어 단어는 과탐하지 않는다)*

## 작업·검증 절차

- 프로젝트 로컬 `impeccable` (`--scope=project`)과 `scripts/audit_gate.py`를 통과해야 라운드 완료로 인정한다.
- 이 프로젝트는 홈 레포(`/home/jin/home`) 옆에 위치하며, 완료 매듭 기록은 `python3 /home/jin/home/tools/note.py`로만 남긴다.
