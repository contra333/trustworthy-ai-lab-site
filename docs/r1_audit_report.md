# R1 독립 감사 보고 · Trustworthy AI Lab 사이트

2026-12-02 · 감사 범위: `crawl-astra@cd8f0ce`, `ref-design-astra@f373994`, `gate-sol@527ff3b` (경로 앞부분은 모두 `/home/jin/orca/workspaces/trustworthy-ai-lab-site/`)

읽기 전용으로 감사했다. 감사 후 세 worktree 모두 `git status` 변경이 0건이고 HEAD도 그대로다. 홈 레포의 `M areas/research.md, log.md, now.md`는 감사 전부터 있던 변경이다. 검증 스크립트, 반례 fixture, 실행 결과는 `/tmp/claude-1000/-home-jin-home/cb0222f1-8cb2-4943-8cb2-8d949e4da96e/scratchpad/`에 있다(`fx/`, `gate_results.txt`, `impeccable_results.txt`, `render_check.py`, `photos_check.py`). `impeccable detect`를 실행할 때는 이미 설치되어 있던 `~/.impeccable/bin/0.1.34` 엔진을 썼다. 엔진 파일의 mtime은 바뀌지 않았다.

---

## 1. 종합 판정

| 워커 | 판정 | 근거 |
|---|---|---|
| `crawl-astra` | **승격 가능** (P2 보강 권장) | 원문 손실이 없다. 세 가지 방법으로 독립 확인했다. ① `verify_backup.py` 라이브 재실행 결과 `pages=7 paragraphs=214 image_occurrences=78 link_occurrences=157 differences=0`, exit 0. ② 역방향 대조에서 YAML 문자열 가운데 원문 문단에 없는 것은 링크·메뉴 라벨 6개뿐이었다. 창작한 문장은 없다. ③ 라이브 페이지를 Chromium으로 렌더링해 대조했다. 렌더링된 텍스트 가운데 아카이브에 없는 줄은 0개이고, 고유 이미지 수는 7페이지 모두 manifest와 일치한다(photos 70/70, people 4/4, professor 2/2). 정적 HTML 8개 파일에서 iframe·embed·object·video는 0개다. ④ Photos는 DOM 순서(사진들 → 캡션)로 40앨범을 다시 묶었다. (캡션, 사진 목록) 쌍 40개가 YAML과 완전히 일치하고 남는 사진은 0장이다. |
| `ref-design-astra` | **조건부 승격** | 금지 패턴이 없다. 밀키 배경, 왼쪽 바, 아이콘 타일, 카드 중첩을 모두 명시적으로 금지한다(DESIGN.md:51). 토큰 명암비도 재계산해 보니 정확하다(18.62 / 7.58 / 6.73:1). 다만 원문 블록 일부와 publications·old-link 경로, 다중 사진 앨범이 설계에서 빠졌다(D1–D3). 아트워크 프롬프트는 ChatGPT에서 실행하기 전에 비율·문구·후처리를 고쳐야 한다(3절). |
| `gate-sol` | **보완 필요** | 뼈대, 배포 템플릿, 워커 자체 테스트는 정상이다. 재실행 결과 `test_audit_gate.py` 3/3 OK, `audit_gate.py dist/` PASS. 하지만 내가 만든 우회 반례 25개 중 22개가 게이트를 통과했고, 그중 21개는 `impeccable detect`도 통과했다. 따라서 `npm run build` 파이프라인 전체에 구멍이 있다. 핵심 금지 패턴(밀키 틴트, 왼쪽 바, 저대비, 경로 누출)이 뚫린다. 반대로 정상 연구 문장("LLM agents", "from scratch")은 빌드를 막는다. |

P0(데이터 손실이나 되돌릴 수 없는 손상)는 없다.

---

## 2. P0/P1 결함

### gate-sol (P1 8건 + 조건부 1건)

반례는 모두 실행해서 확인했다. "둘 다 통과"는 `audit_gate.py`와 `impeccable detect`가 모두 exit 0이라는 뜻이고, 이것만 파이프라인 구멍이다. 전체 표는 부록에 있다.

**G1. 밀키 틴트 우회: 색을 합성하지 않고 원래 값으로 검사한다** (`scripts/audit_dom.js:17-20` `tint()`, :44, :54)
- 반례(모두 둘 다 통과):
  - `section{background:rgba(23,94,86,.06);padding:32px}`: 실제 렌더 픽셀은 **#F1F6F5**로, 금지색 #F2F6F5와 사실상 같다.
  - `.band{background:#175E56;opacity:.06}`: 렌더 #F1F6F5.
  - `body{background:#F0F9FF}`: 한 채널이 255여서 `max<255` 조건을 빠져나간다.
  - `section{background:#E6F2F0}`: 최소 채널이 230이어서 235 대역을 벗어난다.
  - 텍스트 없는 띠 `background-image:linear-gradient(#F2F6F5,#F2F6F5)`.
- 수정: 헌장(`AGENTS.md:9`)이 허용하는 배경은 `#FFFFFF`와 `#111315`뿐이다. 대역을 넓히는 대신 허용 목록으로 바꾼다. 보이는 모든 요소에 대해 배경을 알파와 조상 opacity까지 포함해 부모의 실제 칠해진 색 위에 합성한다. 결과가 두 색이 아니면 실패로 처리한다. 사진(`<img>`)은 예외로 둔다. 단색 gradient의 색 정지점도 같은 규칙으로 검사한다.
- CSS 변수를 거친 틴트(`:root{--surface:#F2F6F5} section{background:var(--surface)}`)는 **잡힌다**(`css-milky-background`, `milky-background`).

**G2. 왼쪽 세로 바 우회: `border-left`만 검사한다** (`audit_dom.js:45`, :55)
- 반례(둘 다 통과):
  - `box-shadow: inset 4px 0 0 #175E56`: 렌더 픽셀 #175E56.
  - `::before{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:#175E56}`.
- 수정: x 오프셋이 양수이고 색이 강조색인 inset `box-shadow`를 검사한다. 폭 ≤ 8px이고 높이 ≥ 2×폭이며 배경이 강조색인 `::before`/`::after` 박스를 검사한다. 왼쪽 하드 스톱이 있는 gradient도 검사한다.

**G3. 제목 위 아이콘 타일 우회: `previousElementSibling`만 본다** (`audit_dom.js:67-72`)
- 반례(둘 다 통과): `<div class="tile">★</div><div><h3>Research</h3><p>…</p></div>`. 카드 컴포넌트에서 가장 흔한 마크업이다.
- 수정: 형제 관계 대신 위치로 찾는다. 제목 위쪽 48px 안에서 가로로 겹치는 20–100px 둥근 정사각형을 찾는다.

**G4. 계산값과 실제 칠해지는 값이 다르다** (`audit_dom.js:79-93`)
- 반례(둘 다 통과):
  - `footer{color:#111315;-webkit-text-fill-color:#d0d0d0}`: 실제 칠해지는 색은 #d0d0d0(흰 배경 대비 약 1.5:1)인데 게이트는 #111315로 계산한다.
  - `small{font-size:14px;transform:scale(.5)}`: computed 14px, 실제 글자 높이는 약 7px.
  - SVG `<text fill="#dddddd">Source…</text>`: SVG 글자는 `color`가 아니라 `fill`로 칠해진다.
- 수정: `webkitTextFillColor`를 우선 사용한다. 텍스트 조상의 `transform` 배율을 곱한다. SVG 텍스트는 `fill`로 계산한다.
- **잡힌 것**: 반투명 글자색 `footer{color:rgba(17,19,21,.35)}`와 `footer{opacity:.35}`는 게이트가 exit 1로 막는다. `::before` 오버레이로 만든 저대비는 게이트는 놓치지만 impeccable이 `low-contrast`로 잡는다.

**G5. 검사 폭이 390/1280px뿐이다** (`scripts/audit_gate.py:85`). DESIGN이 요구하는 폭은 320/390/768/1024/1440이다(DESIGN.md:53).
- 반례(둘 다 통과): `@media (min-width:700px) and (max-width:1100px){footer{font-size:10px;color:#bbb}}`. DESIGN의 태블릿 레이아웃(768–1023, DESIGN.md:33)은 한 번도 측정되지 않는다.
- 수정: DESIGN의 5개 폭을 그대로 쓴다.

**G6. 누출 검사가 HTML 텍스트와 속성에만 걸린다** (`audit_gate.py:22-41`에 `handle_comment`가 없다. :58은 CSS 틴트만 본다. JS/SVG/XML은 검사하지 않는다.)
- 반례(둘 다 통과):
  - HTML 주석 `<!-- /home/jin/…/src/data/people.yaml -->`
  - 인라인 `<script>` 문자열의 `/home/jin/orca/raw_backup/x`
  - 외부 CSS의 `sourceMappingURL=/home/jin/…`, `url(/home/jin/scratch/bg.png)`
  - SVG 파일의 `inkscape:export-filename="/home/jin/scratch/hero_v3.png"`. 히어로를 벡터화해 SVG로 낼 때 실제로 생기기 쉬운 경로다.
- 헌장(`AGENTS.md:13`)에 적힌 패턴은 모두 정규식에 들어 있다(`audit_gate.py:19`). 헌장의 "등"에 해당하는 변종은 놓친다. 아래 셋은 둘 다 통과했다.
  - `/mnt/c/Users/jin/…`: 이 사용자의 WSL 경로 형태다.
  - `file:///C:/Users/…`
  - `src/data/people.yaml`: 이 프로젝트 자신의 데이터 형식이다.
- 수정: HTML은 주석까지 검사한다(`handle_comment`). `dist/` 안의 나머지 텍스트 파일(css/js/svg/xml/txt/webmanifest)은 원본 바이트를 검사하되 **경로 모양 패턴만** 적용한다: `/home/`, `/mnt/[a-z]/`, `[A-Za-z]:[\\/]Users`, `\\wsl`, `/tmp/`, `src/data/`, `raw_backup`. JS에 확장자 패턴(`\.json\b` 등)을 걸면 `r.json()` 같은 코드가 과탐이 된다(G7과 같은 종류). HTML 텍스트에는 확장자 패턴에 `\.(ya?ml|astro|toml|env)\b`를 더한다. SVG는 svgo로 metadata를 제거한다.

**G7. 과탐: 정상 연구 문장이 배포를 막는다** (`audit_gate.py:19`, `audit_dom.js:28`의 `re.I`/`/i`)
- 반례(게이트 exit 1, `internal-leak`):
  - "Uncertainty-aware LLM **agents** …"
  - "Training … from **scratch** …"
  - "The **status** of calibration …"
  - 멤버의 GitHub `…/README.md` 링크
- 빌드가 fail-closed이므로(`package.json`의 `build`가 `audit:gate`를 연결한다) 교수님이 뉴스 YAML 한 줄에 "agents"를 넣으면 배포가 멈춘다. 이 연구실 주제(LLM, abstention)에서는 충분히 나올 단어다. README의 목표 2("한 줄 수정 → 자동 재배포")와 충돌한다.
- 분류: `scratch`, `AGENTS`, `STATUS`, `palettes`는 **헌장 자체의 목록**에서 왔다. 워커는 대소문자 무시만 더했다. 대소문자를 구분하게 바꾸면 agents/status는 풀리지만 "from scratch"는 남는다. 그래서 **헌장 문구를 정할 사람은 코디네이터**다. 제안: 파일명 형태만 막는다(`AGENTS.md`, `STATUS.md`, `/scratch`, `scratchpad`, `palettes/`, `visual_design`).
- 테스트에 정상 문장(negative) fixture를 추가해야 한다.

**G8. 카드 중첩과 보라 그라데이션 판별이 계산값 문자열 파싱에 의존한다** (`audit_dom.js:60`, :46, :58)
- 반례(둘 다 통과):
  - b19p `.card{border:1px solid #111;border-radius:0 16px 16px 0}`를 두 겹으로 중첩. `parseFloat("0px 16px 16px 0px")`는 0이므로 카드로 인식되지 않는다.
  - b18b `linear-gradient(90deg, oklch(0.55 0.22 300), oklch(0.6 0.2 280))` 보라 띠(글자 없음). 계산값에 `rgb()`가 없어 정규식 `/rgba?\([^)]+\)/`가 색을 하나도 찾지 못한다.
- 수정:
  - 카드 판별은 네 모서리 radius(`borderTopLeftRadius` 등)의 최댓값과 네 변의 border 폭을 각각 읽는다.
  - gradient 색 정지점은 `rgb|hsl|oklch|oklab|lab|lch|color()` 함수와 색 이름을 모두 뽑는다. 각 정지점을 canvas로 sRGB로 바꾼 뒤 색상(hue)과 채도로 보라를 판정한다.
  - 글자가 있는 보라·틴트 gradient는 지금도 `contrast-unverifiable`로 우연히 막힌다. 글자가 없는 장식 띠는 통과한다.

**G9 (조건부 P1). Cloudflare Pages 빌드 경로를 검증하지 않았다**
- 확인한 것: `docs/audit_gate.md:19`는 CF 빌드 환경에 Python/Playwright가 필요하다고만 적고 설치 방법은 적지 않았다. 워크플로는 GitHub Pages용 하나뿐이다. 실제 배포는 하지 않았다(`scaffold_gate_report.md:61`).
- 추측: CF 빌드 이미지에서 `playwright install --with-deps`가 apt/root 권한 문제로 실패할 수 있다. 그러면 게이트가 fail-closed로 동작해 배포되지 않는다.
- 확인 방법: CF preview 빌드를 한 번 돌려 본다.
- 어느 쪽이든 통하는 수정: 빌드와 게이트는 GitHub Actions에서 돌리고, `dist`는 GitHub Pages나 `wrangler pages deploy`(direct upload, 무료)로 올린다.

### ref-design-astra (P1 3건, 프롬프트는 3절)

**D1. Home 설계에서 원문 블록이 빠졌다** (DESIGN.md:41)
- DESIGN의 Home 행에는 Research, Application Areas, Current Research, Recent News만 있다. DESIGN.md를 검색해 보면 `Join`, `Track`, `venue`, `old`, `archive`가 0건이다.
- 빠진 원문은 셋이다.
  - Join Us: 소개 2문단, Research Training, Target venues 2줄, Track A–D. `home.txt:26-37`, `site.yaml:19-35`
  - 접힌 한국어 뉴스 8건: `home.txt:38-46`, `news.yaml:16-27`
  - `old` 링크로 가는 2021–2024 아카이브 54건: `news.yaml:28-89`
- DESIGN만 따라 구현하면 교수님 원문이 빠지고, 이는 `AGENTS.md:6` 위반이다.
- 수정: Home 행에 세 블록의 순서와 처리를 추가한다. DESIGN.md:15의 "Home 마지막 문의 구역" 다크 섹션이 Join Us를 뜻한다면 그렇다고 명시한다.

**D2. publications·old-link의 경로가 정해지지 않았다**
- 수집 결과는 7페이지다(manifest에 publications 논문 11편과 old-link가 포함). DESIGN은 경로를 5개로 고정하고(DESIGN.md:34-35) Publications 링크의 "목적지를 유지"한다고 적었다(:42). 현재 데이터에서 그 목적지는 Google Sites URL이다(`people.yaml:15`). Google 사이트를 닫으면 링크가 죽는다.
- 수정: 메뉴에 넣지 않는 경로 `/publications/`와 `/news/archive/`를 만든다. "제6의 메뉴 금지"(:42)와 충돌하지 않는다. 이렇게 하면 `test_audit_gate.py:22`의 `pages == 5` 단정도 고쳐야 한다.

**D3. Photos의 다중 사진 앨범을 설계하지 않았다** (DESIGN.md:44)
- 40앨범 중 15개가 2–5장짜리이고, 여기에 69장 중 44장이 들어 있다. 원본에서는 캐러셀이었다(manifest `role: slide`). DESIGN.md에는 "carousel"이나 "slide"라는 말이 없다. 항목마다 figure/figcaption을 둔다고만 했고 5장짜리 앨범을 배치하는 방법은 없다.
- 연도 점프 링크는 캡션 날짜를 파싱해야 하는데, 날짜 표기가 섞여 있다. `[2026.7]`처럼 한 자리 월(4·5·7)과 `[2025.07]`처럼 두 자리 월이 함께 쓰인다.
- 수정: 앨범 하나를 `<figure>` 하나로 만들고, 그 안에 정적 사진 그리드를 둔다(JS 캐러셀 불필요). 캡션은 한 번만 쓴다. 연도는 `\[(\d{4})\.`로 추출하고 원문 표기는 바꾸지 않는다.

### crawl-astra (P1 없음, P2)

- **C1. `verify_backup.py`에서 느슨한 부분.** 반대로 정직한 부분은 셋이다. 라이브 문단과 아카이브 문단을 대조하고, 라이브 링크와 `links.json`을 대조하고, 이미지 78개를 라이브에서 받아 바이트 단위로 대조한다. 리다이렉트도 차단한다(:30). 느슨한 부분은 넷이다.
  - YAML 검사가 모든 파일을 합친 문자열 집합에 들어 있는지만 본다(`verify_backup.py:108`, `data_strings` :76-85). 페이지 귀속, 순서, 역방향은 검사하지 않는다.
  - Photos는 평탄화한 YAML을 워커 자신의 manifest와 비교한다(:130-133). 그래서 캡션이 다른 앨범에 붙어도 통과한다.
  - YAML의 links는 `links.json`과 대조하지 않는다. 내가 수동으로 대조한 결과, 본문 링크는 모두 YAML에 있다.
  - `sha(raw) != info['sha256']`(:116 앞부분)는 자기 일관성 검사일 뿐이다.
  - 지금 데이터는 1절 ④에서 40앨범 전부 일치함을 확인했으므로 P2로 둔다. 앞으로 데이터가 바뀌면 이 검사로는 회귀를 잡지 못한다.
  - 수정: 라이브 DOM에서 앨범을 다시 묶어 YAML과 비교하는 검사, 페이지별 YAML 링크와 `links.json`의 대조, 역방향 대조를 추가한다.
- **C2. YAML은 아카이브로는 정확하지만 바로 렌더할 형태는 아니다.**
  - NBSP로 시작하는 문자열: `news.yaml:17-20`, `:37`, `people.yaml:82`, `:92`, `:105`, `:115-117`
  - 뉴스 2건이 한 문자열에 들어 있다: `news.yaml:24-26`. 원본도 한 `<p>`에 `<br>`로 이어져 있다.
  - 공백으로 배치를 흉내 낸 연락처: `people.yaml:10-11`
  - 연도 표시가 항목으로 섞인 평탄한 논문 목록: `people.yaml:81-117`
  - 수학용 이탤릭 Unicode로 쓴 직함: `people.yaml:5-9`
  - 처리 방법: 정규화는 YAML이 아니라 **렌더 코드**에서 한다. `verify_backup`이 문자열을 정확히 비교하므로 YAML을 고치면 차이로 잡힌다.
- **C3.** `news.yaml:13-15`의 `paper_pdf`는 원본 페이지에 없다. ACL 메타데이터에서 가져온 값이다(manifest `external_link_checks`에 출처를 적어 두었다). 승인 전에는 렌더하지 않는다(cleanup 제안 8행).
- **C4.** 원본 사이트 상단 브랜드 "Hye-young Jung"은 `<section>` 밖의 사이트 틀이라 YAML에 없다. 새 브랜드는 "Trustworthy AI Lab"이다(`BaseLayout.astro:18`). 브랜드를 바꾸는 것은 결정 사항으로 기록해 둔다.
- **C5.** `verify_backup.py`는 Google 사이트가 살아 있어야 돌아가는 일회성 검증기다. 빌드에 넣지 않는다.

### P2 (나머지)

- **ref-design**
  - `references_analysis.md`의 px·서체 측정치에 스크린샷이나 측정 스크립트가 붙어 있지 않아 재현할 수 없다.
  - 한글 헤딩을 시스템 명조에 맡기면(DESIGN.md:28) OS마다 다르게 보인다. (추측) Linux와 Android에는 AppleMyungjo나 Batang이 없어 일반 serif로 떨어지고, 기기마다 결과가 다를 것이다. 확인: Android 실기기나 Linux Chromium 스크린샷.
  - 직함의 수학 이탤릭 Unicode(`people.yaml:5-9`)는 (추측) 스크린 리더가 글자 단위나 기호 이름으로 읽을 가능성이 높다. 확인: NVDA나 VoiceOver로 한 번 읽혀 본다. cleanup 제안에 낭독 처리 결정을 추가한다.
- **gate-sol: 전역 흔적**
  - `~/.impeccable`에 엔진 `bin/0.1.34`(27MB) 외에 `account/<id>/sign-in-offered`와 `browser/host` 셸 래퍼도 생겼다(모두 22:30). 보고서(`scaffold_gate_report.md:9`, `docs/audit_gate.md:27`)는 엔진 캐시만 언급했다.
  - 확인한 범위: 2026-12-02 22:28–22:36 사이 `~/.codex`, `~/.claude`, `~/.agents`, `~/.gemini`에서 수정된 파일 가운데 impeccable과 관련된 것은 없다. `~/.codex/config.toml` 변경(22:29:15)은 Codex가 `ref-design-astra` worktree를 trust 목록에 등록한 것이다. 스킬 폴더(`~/.agents/skills`, `~/.claude/skills`)에도 impeccable이 없다. 이 범위 안에서는 전역 스킬·설정 오염이 없다.
  - 수정: npm 스크립트에 `IMPECCABLE_HOME=./.cache/impeccable`을 넣는다.
  - (추측) `--providers=codex`로 `.agents/skills`에만 설치했으므로, Claude 워커는 `.claude/skills`를 읽어서 이 스킬을 자동으로 불러오지 않을 것이다.
- **gate-sol: 문서화된 fail-closed** (`docs/audit_gate.md:35`)
  - `<q>`(UA의 open-quote)와 `content:"·"` 구분자가 실패 처리된다. 정책상의 선택이므로 P2다.
  - 제안: 구두점만 담은 content는 허용하고, 부모 글자색으로 대비를 검사한다.
- **gate-sol: 테스트**
  - 탐지 fixture만 있고 과탐(negative)이나 우회 fixture는 없다.
  - `test_clean_build`는 이미 만들어진 `dist`를 검사하고 `pages == 5`를 하드코딩했다.
- **gate-sol: 뼈대와 DESIGN의 차이**
  - 뼈대 토큰이 DESIGN과 다르다. Georgia(`BaseLayout.astro:29`), 링크 #004f52(:31).
  - `lang="en"`(:9)인데 Contact와 뉴스는 한국어다.
  - `site` 값이 `https://example.github.io` 자리표시자다(`astro.config.mjs:5`).
- **배포 비용** (추측, 확인 필요): GitHub Pages를 private 레포에서 쓰려면 유료 플랜이 필요하다. 0원을 지키려면 public 레포를 쓰거나 CF를 쓴다.

---

## 3. `artwork_prompts.md` 4안 비평과 실행 전 보강

**확인(문서의 문구)**
- 네 안 모두 2:1 마스터를 요구한다(:5, :12, :22, :32, :42). 배치는 숫자 좌표("x 55–94%, y 12–88%")와 왼쪽 절반 완전 공백에 의존한다.
- UI 목업을 부를 수 있는 단어가 있다: "continuous into a white **webpage**"(:12), "academic editorial **hero**"(:32), "as a 2:1 **university website hero**"(:42).
- 금지 클리셰(brain, neural network, neon globe, matrix, space)를 프롬프트마다 이름으로 나열한다.
- 1안: 등고선 지도는 관례상 표고 숫자와 측량 기호를 동반한다. 그런데 "survey marks"의 모양을 지정하지 않았다.
- 2안: 두 잉크가 겹치는 곳의 색을 지정하지 않았다. 바코드처럼 읽히면 숫자가 따라 나올 수 있다.
- 4안: "홈에 맞지 않는 조각"은 직소 퍼즐 클리셰와 가깝지만 금지 목록에 없다.
- 선택 절차(:49)는 흰색이 어긋나면 **재생성**으로만 해결한다.

**추측(실행으로 확인할 것)**
- ChatGPT 이미지 출력은 1:1, 3:2, 2:3 위주일 가능성이 높다. 2:1을 요청해도 3:2로 나오면 오른쪽 절반은 정사각형이 아니라 3:4다. 그러면 DESIGN.md:41의 정사각 크롭이 맞지 않는다.
- 생성물이 정확한 #FFFFFF, #175E56을 내는 경우는 드물다. 압축, 종이 톤, 비네팅 때문이다.
- 숫자 좌표 지시는 잘 지켜지지 않는다. 부정 목록의 단어는 오히려 그 대상을 끌어들일 수 있다.

**어느 쪽이든 통하는 보강(4안 공통)**
1. **처음부터 1:1(정사각)로 생성한다.** 히어로 크롭이 곧 결과물이므로 왼쪽 공백과 좌표 지시는 지운다. 대신 "centered, generous pure-white margin of about 12% on every side"로 쓴다. 이렇게 바꾸면 `artwork_prompts.md:5`(공통 배치)와 `DESIGN.md:41`("전폭 원본의 오른쪽 부분을 잘라 쓴 별도 자산")도 같이 고쳐야 한다.
2. **website, webpage, hero, university lab을 지운다.** 대상만 묘사한다("a flat two-ink print illustration").
3. **후처리를 의무로 한다.** 모든 채널이 245 이상인 픽셀은 #FFFFFF(또는 투명)로 바꾸고, 나머지는 #111315/#175E56 중 가까운 색으로 매핑한다. 가능하면 potrace로 SVG를 만들고 svgo로 metadata를 지운다. 게이트가 SVG를 검사하지 않기 때문이다(G6). 이렇게 하면 흰색 접합 검사가 재생성 운이 아니라 결정적 절차가 된다.
4. 부정 지시는 한 절로 줄인다: "Nothing else in the image: no text, numerals, labels, frame or logo." 안별 핵심 금지만 따로 남긴다.

**1안 즉시 교체 문구(제안)**

정확한 색은 후처리(3번)에서 맞추므로 프롬프트에서는 hex 코드를 뺐다. (추측) hex 문자열이 이미지 안의 글자로 찍힐 경로를 하나 줄이기 위해서다.
```text
Square 1:1 flat illustration. A small topographic survey seen from directly above: seven unlabeled, irregular, nested contour lines in one uniform near-black line weight. On the right side the lines stop at open, staggered ends, leaving an empty unmapped wedge. Inside that wedge, three small solid dark blue-green dots, spaced apart and not connected to anything. Centered, with generous pure-white margin on every side. Flat pure white background with no paper texture, vignette or shadow. Only those two ink colors. No numbers or elevation labels on the lines, no letters, frame, legend, compass or north arrow.
```

**나머지 안의 한 줄 보강**
- 2안: "Where the two impressions overlap, teal sits fully on top; no mixed third color. Not a barcode; no digits."
- 3안: "academic editorial hero"를 지우고 "seen flat from directly above, cut-paper"만 남긴다.
- 4안: "Not a jigsaw puzzle piece."를 추가한다. "seed shell" 대신 "asymmetric pebble outline"을 쓰고, "university website hero"를 지운다.

**1순위 판단:** **조건부로 동의한다.** 1안은 원문 연구 질문 셋 중 둘에 곧바로 대응한다. Uncertainty & Decision-Making은 기권(멈춘 선)에, Failure, Anomaly & Safety는 OOD(떨어진 점)에 해당한다(`home.txt:6-11`). 두 잉크 제약도 견딘다. 위험은 등고선 패턴이 흔한 테크 배경 모티프라는 점이다. 차별점은 "열린 끝 + 빈 쐐기"뿐이므로, 160px로 줄였을 때 그 차이가 보이는지가 채택 조건이다. 1안과 4안(직소 금지를 보강한 것)을 함께 생성해 320/160px에서 비교한 뒤 고르기를 권한다.

---

## 4. 라운드 2 통합 시 충돌·주의 지점

1. **이미지 경로 ↔ 게이트**
   - YAML에 `raw_backup/images/…` 참조가 78개 있다(photos 69, site 5, people 4). 게이트 LEAK 정규식이 `raw_backup`을 막는다(`audit_gate.py:19`).
   - 따라서 `raw_backup`을 `public/`에 복사하지 않는다. `import.meta.glob('/raw_backup/images/*', {eager:true})`와 astro:assets로 처리한다. sharp는 gate-sol의 node_modules에 있다.
   - (추측) astro:assets의 출력 파일명은 `/_astro/<원본 파일명>.<hash>.<ext>` 형태라서 디렉터리 이름 `raw_backup`이 들어가지 않을 것이다. 확인: 라운드 2의 첫 빌드 뒤 `grep -r raw_backup dist/`.
   - 이미지는 88개 파일, 32MB다. 가장 큰 파일은 contact 배경 PNG(4.9MB)와 home 배경 PNG(2.1MB)다. 폭을 제한한 파생본을 쓴다.
2. **내비게이션 원본이 둘이다.**
   - crawl의 `site.yaml:8-18`은 Google Sites 절대 URL이고, gate의 `src/data/navigation.yaml`은 상대 경로다. gate 쪽 것만 렌더한다.
   - `news.yaml:28-30`의 `archive_link`와 `people.yaml:14-15`의 Publications 링크는 D2에서 정한 내부 경로로 바꾼다. 이는 원문 변경이 아니라 렌더할 때 목적지를 매핑하는 일이다.
3. **데이터 로더 호환성**은 확인했다. 파일명이 겹치지 않는다(crawl 6개, gate `navigation.yaml`). 로더 정규식(`data.ts:8`)이 모든 이름을 허용한다. gate의 js-yaml 4.1.1로 파싱한 결과가 PyYAML 결과와 6개 파일 모두 동일하다(NBSP, `\U` 이스케이프, 개행 포함).
4. **정규화는 코드에서 한다**(C2). YAML 문자열은 그대로 두어 `verify_backup` 정확 비교와 원문 보존을 함께 지킨다.
5. **검사 폭이 다르다.** 게이트는 390/1280, DESIGN은 320/390/768/1024/1440이다(G5).
   - DESIGN이 오버레이 글자를 금지하므로 게이트의 `contrast-unverifiable`과 일치한다.
   - 구분자를 CSS `content`로 만들면 게이트에서 실패한다. YAML이 이미 "·"를 문자로 갖고 있으니 그 문자를 그대로 쓴다.
6. **페이지 수**: D2에서 경로를 추가하면 `test_audit_gate.py:22`의 `pages == 5`를 고쳐야 한다.
7. **언어 속성**: `BaseLayout.astro:9`가 `lang="en"`이다. 한국어 블록(Contact, 접힌 뉴스, 아카이브, 캡션)에 `lang="ko"`를 붙여야 DESIGN.md:28의 한글 폰트 폴백을 `:lang(ko)`로 걸 수 있다.
8. **히어로 자산**: SVG로 낸다면 게이트가 SVG를 검사하지 않는다(G6). svgo를 적용하고 검사 범위를 넓힌다. alt는 빈 문자열이다(DESIGN.md:51).
9. **토큰**: 뼈대의 #004f52·Georgia를 DESIGN 토큰(#175E56, Source Serif 4 등)으로 바꾼다.
10. **Python 환경이 갈라져 있다.** `verify_backup`에는 bs4/yaml이 필요하고(이 머신에서는 `/home/jin/envs/research`), 게이트에는 playwright가 필요하다(`/home/jin/.venvs/web-tools`). 홈 규칙대로 프로젝트 `.venv` 하나로 합칠 것을 권한다.

---

## 부록: 게이트 반례 실행 결과

`G` = `audit_gate.py` exit, `I` = `impeccable detect` exit. 0이면 통과(놓침)다.

| fixture | G | I | 비고 |
|---|---|---|---|
| b01p rgba(23,94,86,.06) 배경 (렌더 #F1F6F5) | 0 | 0 | 둘 다 놓침 |
| b20 teal 띠 opacity .06 (렌더 #F1F6F5) | 0 | 0 | 둘 다 놓침 |
| b02 #F0F9FF | 0 | 0 | 둘 다 놓침 |
| b03p #E6F2F0 | 0 | 0 | 둘 다 놓침 |
| b04b 단색 gradient 틴트 띠(글자 없음) | 0 | 0 | 둘 다 놓침 (G1, 글자가 있으면 G=1 unverifiable) |
| b05 CSS 변수 틴트 | 1 | – | 잡힘 |
| b06 inset box-shadow 왼쪽 바 | 0 | 0 | 둘 다 놓침 |
| b07 ::before 왼쪽 바 | 0 | 0 | 둘 다 놓침 |
| b08 래퍼로 감싼 아이콘 타일 | 0 | 0 | 둘 다 놓침 |
| b09 -webkit-text-fill-color 저대비 | 0 | 0 | 둘 다 놓침 |
| b10 transform scale(.5) 글자 | 0 | 0 | 둘 다 놓침 |
| b11 태블릿 전용 media 10px/#bbb | 0 | 0 | 둘 다 놓침 |
| b12 SVG text fill #ddd | 0 | 0 | 둘 다 놓침 |
| b13 ::before 어두운 오버레이 저대비 | 0 | 2 | impeccable이 잡음 |
| b14 HTML 주석 경로 | 0 | 0 | 둘 다 놓침 |
| b15 /mnt/c/Users | 0 | 0 | 둘 다 놓침 |
| b16 file:///C:/Users | 0 | 0 | 둘 다 놓침 |
| b17 src/data/people.yaml | 0 | 0 | 둘 다 놓침 |
| b18b oklch 보라 gradient 띠(글자 없음) | 0 | 0 | 둘 다 놓침 (G8, 글자가 있으면 G=1 unverifiable) |
| b19p 비대칭 radius 중첩 카드 | 0 | 0 | 둘 다 놓침 (G8) |
| b21 인라인 script 경로 | 0 | 0 | 둘 다 놓침 |
| b22 CSS 파일 경로 | 0 | 0 | 둘 다 놓침 |
| b23 SVG 파일 metadata 경로 | 0 | 0 | 둘 다 놓침 |
| b24 rgba(…,.35) 글자색 | 1 | 2 | 잡힘 |
| b25 footer opacity .35 | 1 | – | 잡힘 |
| f01 "LLM agents" | 1 | 0 | 게이트 과탐 |
| f02 "from scratch" | 1 | 0 | 게이트 과탐 |
| f03 "status" | 1 | – | 게이트 과탐 |
| f04 `<q>` | 1 | 0 | 문서화된 fail-closed |
| f05 GitHub README.md 링크 | 1 | – | 게이트 과탐 |
| f06 content:"·" 구분자 | 1 | – | 문서화된 fail-closed |
