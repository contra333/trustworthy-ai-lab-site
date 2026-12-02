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
IMPECCABLE_HOME=./.cache/impeccable npx impeccable detect dist/
```

이 머신에서는 `PATH=/home/jin/.venvs/web-tools/bin:$PATH npm run build`와 `/home/jin/.venvs/web-tools/bin/python scripts/test_audit_gate.py`를 사용한다. Python 환경에 Playwright와 해당 버전의 Chromium이 필요하다. `npm run build`는 Astro 빌드 후 `audit:slop`와 `audit:gate`를 순서대로 실행하며, 하나라도 실패하면 빌드 명령이 실패한다. `npx astro build` 단독 실행은 게이트를 거치지 않으므로 배포에는 사용하지 않는다.

`BASE_PATH=/repository/ SITE_URL=https://owner.github.io npm run build`로 GitHub Pages 하위 경로를 지원한다. YAML은 `src/data`에서 빌드 시 raw import 후 js-yaml로 파싱하며 런타임 서버가 없다. GitHub Actions 템플릿은 수동 실행만 허용하며 Pages 설정과 `BASE_PATH`, `SITE_URL` repository variables를 지정한 후 사용한다. 배포나 push는 수행하지 않았다.

### Cloudflare Pages 0원 배포 권장 경로

권장 방식은 GitHub Actions Ubuntu runner에서 Node/Python 의존성과 Chromium(`python -m playwright install --with-deps chromium`)을 설치하고 `BASE_PATH=/ npm run build` 및 `python scripts/test_audit_gate.py`를 통과시킨 뒤, 검증된 `dist`를 업로드하는 것이다. 기본 Cloudflare Pages 빌드 이미지에 Playwright 실행 환경이 준비되어 있다고 가정하지 않는다. 현재 Pages의 Free 플랜과 GitHub Actions의 무료 사용 범위 안에서 운영하도록 계정 한도는 배포 전에 확인한다.

Cloudflare를 쓸 경우 동일 CI job의 마지막 단계에 `npx wrangler pages deploy dist --project-name <project-name>`를 둔다. 인증에는 CI secrets의 `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`를 사용하며 값을 저장소에 넣지 않는다. GitHub Pages를 쓸 경우 기존 워크플로우처럼 `actions/upload-pages-artifact`로 `dist`를 업로드하고 `actions/deploy-pages`로 배포한다. 이 문서는 배포 경로만 제시하며 실제 배포/계정 변경을 실행하지 않는다.

## Impeccable 범위

```bash
IMPECCABLE_HOME=./.cache/impeccable npx impeccable@4.13.0 install --scope=project --providers=codex --no-hooks --yes
```

확인한 비대화형 플래그로 현재 프로젝트의 `.agents/skills/impeccable/`에 설치했다. 전역 `.agents`, `.codex`, `.claude`, `.gemini` 설정/스킬은 수정하지 않았다. 초회 설치 당시의 전역 엔진 캐시는 역사적 기록이며 현재 `audit:slop`는 `IMPECCABLE_HOME=./.cache/impeccable`을 지정한다. npm의 프로젝트 로컬 native optional dependency를 우선 사용하고, 캐시 fallback이 필요할 때도 프로젝트 `.cache/`만 사용하므로 `~/.impeccable`에 의존하지 않는다. `.cache/`는 Git에서 제외한다. npm 패키지는 lockfile에 고정했다. 별도 유료 API나 계정은 사용하지 않는다. 설치된 디자인 스킬 묶음은 프로젝트에 포함되지만 공개 사이트로 복사되지 않는다. 해당 npm script는 현재 WSL/Linux CI의 POSIX shell 환경을 대상으로 한다.

## 차단 규칙

- HTML 텍스트/모든 속성/주석과 렌더된 DOM에서 내부 경로·파일명을 검사한다. `.md/.json/.py/.yaml/.yml/.astro/.toml/.env` 확장자는 공개 텍스트·속성에 적용한다. 일반 단어 `agents`, `scratch`, `status`, `palettes`는 허용하고, `AGENTS.md`, `STATUS.md`, `experiments.md`, `visual_design`, `palettes/`, `/scratch`, `scratchpad`는 차단한다. 외부 HTTPS `github.com` 링크의 href와 링크 텍스트는 일반 확장자 검사에서 제외하여 `README.md` 링크를 허용한다. 명시적 내부 파일명과 경로는 이 예외에서도 차단한다.
- 별도 CSS/JS/MJS/SVG/XML/TXT/webmanifest 산출물은 연결 여부와 무관하게 원본 바이트에서 `/home/`, `/mnt/[a-z]/`, drive `Users`, `file:///`, WSL, `/tmp/`, `src/data/`, `raw_backup` 경로 형태를 검사한다. JS의 일반 `.json` 문자열은 차단하지 않는다. 누출을 찾으면 DOM 실행 전에 실패하며 JSON의 `measured_viewports`는 빈 배열로 남긴다.
- 가시 요소의 자체 배경색·gradient stop을 부모 배경과 합성하고 각 조상의 opacity 그룹을 적용한다. 최종 색의 허용 목록은 흰색 `#FFFFFF`, 다크 `#111315`이며 Canvas/알파 양자화 오차는 채널당 1 이내만 허용한다. rgba/opacity로 만든 틴트, 푸른 틴트, 상수 gradient 틴트도 실패한다. 사진 `<img>`와 높이 64px·폭 240px 이하의 semantic button/`role=button`은 배경 허용 목록에서만 제외한다. 배지는 `data-audit-background="badge"` 명시, 40자 이하, 폭 160px·높이 64px 이하가 필요하다. 이 예외는 글자 대비/크기, 바, 보라 gradient를 면제하지 않는다.
- 정적 CSS 문자열 및 Chromium CSSOM으로 미사용 selector/비활성 media rule/inline style도 검사한다. 2px 이상 강조색 왼쪽 border, 양수 x 오프셋의 강조색 inset shadow, 좁고 긴(폭 8px 이하·높이 폭의 2배 이상) 강조색 pseudo-element, 왼쪽 hard-stop gradient를 차단한다. 색 함수와 이름은 Canvas sRGB로 변환하고 hue 250–330도·채도 0.15 이상을 보라로 판정한다.
- 제목 위 48px 내에서 가로로 겹치는 둥근 20–100px 타일을 DOM 형제 관계와 무관하게 탐지한다. 중첩 카드는 네 모서리 radius와 네 변 border 폭을 개별 검사한다.
- 각 페이지의 `320, 390, 768, 1024, 1440`px viewport에서 모든 가시 텍스트 노드의 실제 font-size 12px 이상, WCAG 대비 4.5:1 이상을 검사한다. CSS/조상 scale과 SVG screen transform을 폰트 크기에 반영한다. HTML은 `-webkit-text-fill-color`, SVG text는 `fill`을 우선 사용한다. 스크롤 아래 footer도 검사하고 조상 배경/opacity를 합성한다. 큰 글자도 동일한 4.5:1 정책을 적용한다.
- 텍스트 배경의 이미지/그라데이션, filter, blend, text-shadow와 CSS generated content는 대비를 확정하지 못하므로 자동 PASS시키지 않고 실패시킨다. 외부 리소스를 차단하고 누락 리소스/브라우저 실행 실패/빈 build도 실패시킨다.
- 비상수 gradient는 stop 색이 모두 흰색/다크여도 중간 픽셀을 허용 목록으로 증명하지 못하므로 배경 검사에서 실패시킨다. 상수 gradient도 최종 합성색이 허용 목록 안에 있어야 한다.
- stdout은 JSON, stderr는 사람용 요약이며 위반/실행 오류는 exit 1이다.

## 한계

WCAG 전체 적합성 검사나 이미지/canvas 안의 글자 OCR은 아니다. 그림 위 글자는 이 기준선에서 허용하지 않으며 추후 필요한 경우 픽셀 기반 대비 검증을 추가해야 한다. 대비 계산은 DOM 조상 배경 합성에 기반하며 복잡한 형제 요소의 겹침까지 픽셀 실측하지 않는다. 타일/카드와 강조색 판별은 문서화된 휴리스틱이므로 모든 시각 변종을 증명하지 않는다. hover/focus/사용자 상호작용 이후 상태와 지정한 다섯 폭 이외의 responsive 상태는 측정하지 않는다. 임의 인코딩/난독화된 내부 문서명이 모두 검출된다는 보장은 없다.

G1–G9 보완과 회귀 실행 결과는 [게이트 보완 보고서](gate_hardening_report.md)에 기록했다.
