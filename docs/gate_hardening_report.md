# G1–G9 감사 게이트 보완

2026-12-02 · Codex worker · branch `contra333/gate-sol`

## 반영 내용

- G1: 흰색/다크 배경 허용 목록, 알파/조상 opacity 합성색 검사, 작은 semantic button/명시적 badge/사진 예외.
- G2: 강조색 inset shadow, 좁고 긴 pseudo-element, 왼쪽 hard-stop gradient 탐지.
- G3: bounding box 기반 제목 위 타일 탐지로 wrapper/spacer 우회 차단.
- G4: text-fill-color/SVG fill 대비, CSS 조상 scale/SVG screen transform을 반영한 실제 폰트 크기 검사.
- G5: 320/390/768/1024/1440px 측정.
- G6: HTML 주석과 추가 확장자, 연결되지 않은 CSS/JS/MJS/SVG/XML/TXT/webmanifest 경로 바이트 검사. 누출이면 DOM 실행 전 차단하고 `measured_viewports: []`로 표시.
- G7: 일반 연구 단어와 GitHub README 링크 허용, 내부 경로/파일명 형태만 차단.
- G8: 네 모서리와 네 변을 개별 검사하는 카드 판별, 현대 색 함수/색 이름의 Canvas sRGB 변환 후 보라 판정.
- G9/P2: `IMPECCABLE_HOME=./.cache/impeccable`, 캐시 Git 제외, CI 빌드 후 Cloudflare/GitHub Pages 업로드 경로 문서화, 정상 build 페이지 수 `>=5`로 완화.

수정 파일: `.gitignore`, `package.json`, `scripts/audit_gate.py`, `scripts/audit_dom.js`, `scripts/test_audit_gate.py`, `docs/audit_gate.md`, 이 보고서. 사이트 콘텐츠와 디자인은 수정하지 않았다.

## 검증 범위

이 worktree와 원본 저장소에서 `r1_audit_report.md`를 찾지 못했으므로 원본 25개 fixture와의 일대일 동일성을 주장하지 않는다. 요청 본문에 지정된 모든 G1–G8 우회 유형을 재현하고, 원래 12개 fixture를 유지한 확장 회귀로 검증했다. 정상 단어는 일반 문장에서만 허용하며 내부 파일명·경로를 면제하지 않는다.

실행 명령:

```bash
/home/jin/.venvs/web-tools/bin/python scripts/test_audit_gate.py
PATH=/home/jin/.venvs/web-tools/bin:$PATH npm run build
IMPECCABLE_HOME=./.cache/impeccable npx impeccable detect dist/ --json
git diff --check
```

회귀 최종 출력: `Ran 5 tests in 217.199s`, `OK`, exit 0. 정책 위반 fixture 59종은 모두 exit 1이며 각각 의도한 규칙이 검출됨을 assert했다. 별도 산출물 6종 × 경로 형태 9종 = 54조합도 모두 exit 1과 `artifact-path-leak`를 확인했다. 정상 연구 문장/README 링크, 정상 다크, 작은 버튼/배지, 사진, JS의 일반 `.json` 문자열을 포함한 negative fixture 10종은 모두 PASS했다. 정상 `dist`의 `>=5` 페이지 PASS와 빈 build의 exit 1도 확인했다. 정적 누출 검사는 렌더 전 실패하고, 렌더가 필요한 fixture는 지정된 5개 폭에서 검사한다.

최종 `npm run build`는 exit 0, Astro `5 page(s) built`, Impeccable exit 0, DOM 게이트 `PASS: 5 pages, 0 violations`였다. JSON의 `viewports`와 `measured_viewports`는 모두 `[320,390,768,1024,1440]`였고 `findings: []`였다. 별도 project-local Impeccable JSON 스캔도 `[]`, exit 0이었다. `git diff --check`도 exit 0이었다.

Impeccable npm shim 소스와 `require.resolve('@impeccable/cli-linux-x64/package.json')`로 이 프로젝트의 native optional dependency가 우선 사용됨을 확인했다. `IMPECCABLE_BIN` 환경 변수 override도 없었다. 캐시 fallback도 프로젝트 `.cache`를 가리킨다. 이전 라운드의 전역 엔진 캐시는 삭제/수정하지 않았다.

## 남은 한계

배경/대비는 DOM 조상 합성 모델이며 형제 요소 겹침의 screenshot 픽셀/OCR 측정은 아니다. 다색 배경 위 텍스트, filter/blending 등 확정할 수 없는 대비는 실패 처리한다. 버튼/배지는 문서에 명시된 크기와 의미 조건으로 배경색만 예외 처리하며 글자 대비, 금지 바/보라 그라데이션은 계속 검사한다. interaction state/모든 breakpoint/난독화된 path까지 검증했다는 보장은 없다. 실제 배포나 push는 수행하지 않았다.
