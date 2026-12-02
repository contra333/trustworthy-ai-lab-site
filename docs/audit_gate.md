# Static baseline and audit gate

이 라운드는 콘텐츠/디자인 구현 전의 최소 기준선이다. 교수님 소개, 멤버, 뉴스, 사진을 새로 작성하지 않았다.

## 실행

```bash
npm ci
python3 -m pip install -r scripts/requirements-audit.txt
python3 -m playwright install chromium
npm run build
python3 scripts/test_audit_gate.py
python3 scripts/audit_gate.py dist/
npx impeccable detect dist/
```

이 머신에서는 `PATH=/home/jin/.venvs/web-tools/bin:$PATH npm run build`와 `/home/jin/.venvs/web-tools/bin/python scripts/test_audit_gate.py`를 사용한다. Python 환경에 Playwright와 해당 버전의 Chromium이 필요하다. `npm run build`는 Astro 빌드 후 `audit:slop`와 `audit:gate`를 순서대로 실행하며, 하나라도 실패하면 빌드 명령이 실패한다. `npx astro build` 단독 실행은 게이트를 거치지 않으므로 배포에는 사용하지 않는다.

`BASE_PATH=/repository/ SITE_URL=https://owner.github.io npm run build`로 GitHub Pages 하위 경로를 지원한다. Cloudflare Pages는 `BASE_PATH=/`, 빌드 명령 `npm run build`, 출력 `dist`를 사용하며, 빌드 환경에 Python/Playwright를 설치해야 한다. YAML은 `src/data`에서 빌드 시 raw import 후 js-yaml로 파싱하며 런타임 서버가 없다. GitHub Actions 템플릿은 수동 실행만 허용하며 Pages 설정과 `BASE_PATH`, `SITE_URL` repository variables를 지정한 후 사용한다. 배포나 push는 수행하지 않았다.

## Impeccable 범위

```bash
npx impeccable@4.13.0 install --scope=project --providers=codex --no-hooks --yes
```

확인한 비대화형 플래그로 현재 프로젝트의 `.agents/skills/impeccable/`에 설치했다. 전역 `.agents`, `.codex`, `.claude`, `.gemini` 설정/스킬은 수정하지 않았다. 설치기는 별도로 실행 엔진을 `~/.impeccable/bin/0.1.34/`에 캐시한다. npm 패키지는 lockfile에 고정했고 `audit:slop`는 로컬 npm binary로 `impeccable detect dist/`를 실행한다. 별도 유료 API나 계정은 사용하지 않는다. 설치된 디자인 스킬 묶음은 프로젝트에 포함되지만 공개 사이트로 복사되지 않는다.

## 차단 규칙

- HTML 텍스트/모든 속성과 렌더된 DOM에서 내부 경로, 파일 확장자, 내부 문서명 흔적을 검사한다. HTML entity/URL 인코딩도 해제한다. script/style 본문은 공개 가시 텍스트 검사에서 제외한다.
- 정적 CSS 문자열 및 Chromium CSSOM으로 사용하지 않는 selector/비활성 media rule도 조사한다. 금지 틴트와 밝은 회색 계열 배경, 색이 있는 2px 이상 왼쪽 border, 보라 그라데이션을 차단한다. inline style도 검사한다.
- 계산된 스타일로 제목 직전의 둥근 20–100px 아이콘 타일과 조상 요소 안에 중첩된 카드를 휴리스틱 검사한다.
- 각 페이지의 390px/1280px viewport에서 모든 가시 텍스트 노드의 font-size 12px 이상, WCAG 대비 4.5:1 이상을 검사한다. 스크롤 아래의 footer도 검사하며, ancestor 배경과 opacity를 합성한다. 큰 글자도 동일한 4.5:1 정책을 적용한다.
- 텍스트 배경의 이미지/그라데이션, filter, blend, text-shadow와 CSS generated content는 대비를 확정하지 못하므로 자동 PASS시키지 않고 실패시킨다. 외부 리소스를 차단하고 누락 리소스/브라우저 실행 실패/빈 build도 실패시킨다.
- stdout은 JSON, stderr는 사람용 요약이며 위반/실행 오류는 exit 1이다.

## 한계

WCAG 전체 적합성 검사나 이미지/canvas 안의 글자 OCR은 아니다. 그림 위 글자는 이 기준선에서 허용하지 않으며 추후 필요한 경우 픽셀 기반 대비 검증을 추가해야 한다. 대비 계산은 DOM 조상 배경 합성에 기반하며 복잡한 형제 요소의 겹침까지 픽셀 실측하지 않는다. 타일/카드와 강조색 판별은 문서화된 휴리스틱이므로 모든 시각 변종을 증명하지 않는다. hover/focus/사용자 상호작용 이후 상태와 지정한 두 폭 이외의 responsive 상태는 측정하지 않는다. 임의 인코딩/난독화된 내부 문서명이 모두 검출된다는 보장은 없다.
