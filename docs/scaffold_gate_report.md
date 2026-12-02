# Round 1 scaffold and gate 결과

2026-12-02 · Codex worker · branch `contra333/gate-sol`

## 확인한 구현

- Astro 5.18.2 static output, 5페이지, BASE_PATH/SITE_URL 환경변수, YAML raw import/js-yaml 로더. Node v22.22.3에서 빌드했다. 최신 Astro 7.4.14의 Node >=22.23.4 요구사항 때문에 현재 Node와 호환되는 5.18.2를 사용했다.
- `npm run build`에 `impeccable detect dist/`와 Python Playwright 게이트를 연결했다. 교수님 관련 콘텐츠는 생성하지 않았다.
- 프로젝트 안 `.agents/skills/impeccable/`에 비대화형 설치했다. 명령: `npx --yes impeccable@4.13.0 install --scope=project --providers=codex --no-hooks --yes`. 출력: `Installed impeccable into: .agents (project)`. 전역 스킬/설정 디렉터리는 수정하지 않았다. 설치기의 별도 엔진 캐시는 `~/.impeccable/bin/0.1.34/`에 생긴다.
- 내부 텍스트/속성 누출, 금지 CSS/계산 스타일, 아이콘 타일/중첩 카드, 가시 텍스트 12px/대비 4.5:1, 누락 리소스/측정 불가 대비를 차단한다. JSON stdout + 사람용 stderr, 모든 위반/실행 오류 exit 1.

## 생성 파일

- `package.json`, `package-lock.json`, `astro.config.mjs`, `.gitattributes`
- `src/layouts/BaseLayout.astro`, `src/lib/data.ts`, `src/data/navigation.yaml`
- `src/pages/index.astro`, `professor.astro`, `people.astro`, `photos.astro`, `contact.astro`
- `.github/workflows/deploy.yml` (수동 실행 템플릿)
- `scripts/audit_gate.py`, `scripts/audit_dom.js`, `scripts/test_audit_gate.py`, `scripts/requirements-audit.txt`
- `.agents/skills/impeccable/` (공식 프로젝트 로컬 배포본 69파일)
- `docs/audit_gate.md`, `docs/scaffold_gate_report.md`, README 실행 안내

## 실제 실행 결과

```text
PATH=/home/jin/.venvs/web-tools/bin:$PATH npm run build
  Astro: 5 page(s) built
  audit:slop: impeccable detect dist/ → exit 0 (finding 출력 없음)
  audit:gate: PASS: 5 pages, 0 violations → exit 0

BASE_PATH=/lab-preview/ PATH=/home/jin/.venvs/web-tools/bin:$PATH npm run build
  Astro: 5 page(s) built
  audit:slop + audit:gate: PASS, 0 violations → exit 0

/home/jin/.venvs/web-tools/bin/python scripts/test_audit_gate.py
  test_clean_build ... ok
  test_missing_build_fails_closed ... ok
  test_policy_fixtures ... ok
  Ran 3 tests in 30.790s; OK → exit 0
  12 fixtures each exit 1 with the intended rule:
  milky, left-bar, low-contrast-footer, path-leak, tiny-source,
  purple-gradient, icon-tile, attribute-leak, opacity-footer,
  unused-css, nested-cards, inherited-small

/home/jin/.venvs/web-tools/bin/python scripts/audit_gate.py dist/
  PASS: 5 pages, 0 violations → exit 0
  {"status":"PASS","pages":5,"viewports":[390,1280],"violations":0,"findings":[]}

npx impeccable detect dist/
  exit 0 (finding 출력 없음)
npx impeccable detect dist/ --json
  [] → exit 0

git diff --check
  exit 0
```

최종 `dist/`는 기본 `/` 경로 빌드로 복구한 뒤 검증했다. 빌드가 dist를 다시 쓰는 동안 게이트/테스트를 동시에 실행하면 일시적으로 파일 누락을 검출하므로 순차 실행한다.

## 남은 한계 / 미확인

비대화형 설치 제약은 없었다. DOM 조상 배경 합성에 기반한 대비 검사이며 그림/canvas 글자, 복잡한 형제 겹침, 모든 interaction state를 증명하지 않는다. 측정 불가능한 이미지/그라데이션 배경 텍스트 등은 fail-closed 처리한다. 시각 패턴 휴리스틱과 세부 한계는 `docs/audit_gate.md`에 있다. 실제 GitHub Pages/Cloudflare 배포는 실행하지 않았으며 push도 하지 않았다. 후속 콘텐츠·디자인 구현은 이 기준선 밖이다.

공식 설치본에는 trailing whitespace와 Windows CRLF가 포함되어 있어, vendor 파일을 재작성하지 않고 `.gitattributes`로 해당 묶음의 whitespace 검사만 제외했다. 사이트 감사 게이트/Impeccable 검사는 예외 처리하지 않았다.
