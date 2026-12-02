# Trustworthy AI Lab · Arc × Deep Teal

방문자는 첫 화면에서 “When can we trust AI systems?”를 읽고, 그 질문을 누가 어떤 연구로 다루는지 확인할 수 있어야 한다. Arc의 좌측 섹션 제목과 우측 기록 행을 구조의 출발점으로 삼는다. 세리프는 질문과 사람 이름에, 청록은 따라갈 수 있는 링크와 히어로 잉크에 사용한다. 사이트 문장은 수집된 교수님 원문을 기준으로 한다.

## Surface와 글자

| 토큰 | 값 | 쓰임 / 허용 조합 |
|---|---|---|
| paper | #FFFFFF | 전 페이지 기본 바탕, dark 위 텍스트·밑줄·포커스 |
| ink / dark | #111315 | paper 위 본문 18.62:1. 반전 영역 바탕 |
| teal | #175E56 | paper 위 링크·현재 메뉴·포커스 7.58:1 |
| secondary | #555D60 | paper 위 날짜·캡션·출처 6.73:1 |
| rule | #555D60 | 필요한 섹션 끝에만 가로 1px. 장식선 없이도 항목 관계가 읽혀야 함 |

비율은 sRGB 상대휘도로 계산한 불투명 단색 조합이다. Home 하단의 Join Us만 dark로 반전한다. 그 뒤의 접힌 뉴스와 아카이브 진입점은 paper 위에 둔다. 다크 위 모든 텍스트와 링크는 paper(18.62:1)다. 사진 위 오버레이 텍스트, opacity로 낮춘 보조문, 색만으로 구별하는 링크는 사용하지 않는다.

| 역할 | 데스크톱 크기/행간(px) | 모바일 | 서체·굵기 |
|---|---|---|---|
| 연구 질문 H1 | 72/78 | 40/46 | Source Serif 4 400 |
| 내지 H1 / 교수 이름 | 52/60 | 36/42 | Source Serif 4 400 |
| 섹션 H2 | 32/40 | 28/36 | Source Serif 4 400 |
| 항목 H3 | 22/30 | 20/28 | Source Sans 3 600 |
| 본문 | 18/29 | 17/27 | Source Sans 3 400 |
| 메뉴·동작 | 16/24 | 16/24 | Source Sans 3 600 |
| 캡션·출처 | 14/21 | 14/21 | Source Sans 3 400 |
| 연·월·서지 인덱스 | 13/20 | 13/20 | IBM Plex Mono 400 |

구현 단위는 기본 16px의 rem, 제목은 두 끝값 사이에서 clamp로 보간한다. 긴 텍스트는 64ch 이내. 한글 본문은 Pretendard, 한글 헤딩은 자체 호스팅한 무료 Noto Serif KR을 먼저 쓴다. 폰트 로드 실패 시 AppleMyungjo, Batang, Linux·Android의 Noto Serif CJK KR, Pretendard, system-ui, serif 순으로 폴백한다. 한국어 뉴스·캡션·Contact 문단에 lang="ko"를 지정하고 숫자 뒤 한글은 Pretendard로 폴백한다. 영문 세리프 → Georgia, 산세리프 → system-ui, 모노 → monospace 순이다. 영문 세 가족은 Google Fonts OFL 배포본, 한글은 Noto Serif KR·Pretendard 공식 OFL 배포본을 사용한다. 필요한 굵기의 WOFF2와 라이선스를 정적 자산에 동봉하고 한글은 분할 파일을 글리프 범위에 따라 로드한다. font-display: swap, 외부 폰트 호출 없이 첫 화면을 표시한다. [Source Serif 4](https://github.com/google/fonts/tree/main/ofl/sourceserif4) · [Source Sans 3](https://github.com/google/fonts/tree/main/ofl/sourcesans3) · [IBM Plex Mono](https://github.com/google/fonts/tree/main/ofl/ibmplexmono) · [Noto Serif KR](https://github.com/google/fonts/tree/main/ofl/notoserifkr) · [Pretendard](https://github.com/orioncactus/pretendard)

## 지면과 이동

- ≥1024px에서 내용 최대 폭 1248px, 바깥 여백 최소 40px, 12열, gutter 24px. 헤더는 같은 양끝 정렬, 워드마크 왼쪽·메뉴 오른쪽. 섹션 간 96px, 제목과 첫 행 32px, 행 사이 24px. 기본 간격 단위 4/8/12/16/24/32/48/64/96px.
- 768–1023px는 8열, 좌우 32px, gutter 20px, 섹션 간 64px. 767px 이하는 4열, 좌우 20px(360 미만 16px), gutter 12px, 섹션 간 48px. 레일과 목록은 모바일에서 제목 → 목록 한 열로 합친다.
- Home / Professor / People / Photos / Contact의 같은 순서와 이름을 유지한다. 현재 위치에는 밑줄과 aria-current를 함께 쓴다. 좁은 폭에서는 워드마크 오른쪽의 Menu를 native details/summary로 열어 같은 링크를 세로 배열한다. 키보드 포커스는 2px outline과 3px offset, 링크·버튼의 독립 터치 영역은 최소 44 × 44px. 본문 건너뛰기 링크와 페이지당 H1 하나를 둔다.
- 자산과 내부 링크는 정적 호스트의 배포 base를 반영한다. 데이터와 HTML을 빌드할 때 결합한다. 연락처는 mailto/tel, 사진은 정적 파일로 제공한다. 서버 폼·유료 지도 SDK·유료 폰트·로그인 없이 메뉴 5개와 보조 경로 2개가 동작해야 한다.

## 다섯 페이지의 읽기 순서

| 페이지 | 첫 화면과 본문, 실제 콘텐츠에 따른 처리 |
|---|---|
| **Home** | 워드마크 아래 왼쪽 6열에 질문 H1과 원문 소개, 오른쪽 6열에 시그니처 도판. 태블릿 4+4, 모바일 질문 → 소개 → 도판. 처음부터 1:1 정사각 독립 도판을 생성한다. 중심에 모티프를 놓고 사방 약 12% 순백 여백까지 전체를 그대로 표시한다(object-fit: contain). 텍스트는 HTML에 한 번만 둔다. 연구 섹션은 3열 제목 + 9열 본문에 원문 질문을 순서대로 쌓는다. Application Areas, Current Research와 Recent News도 유지한다. 뉴스는 원문 날짜 + 텍스트 두 열, 모바일은 날짜를 위로 올린다. Recent News 다음은 Join Us → 접힌 한국어 뉴스 8건 → old 아카이브 진입점 순이다. |
| **Professor** | H1은 원문 이름, Professor는 현재 메뉴로 식별. 왼쪽 7열 이름·직함·학과·연락, 오른쪽 5열 실제 초상. 모바일은 이름·직함 → 초상 → 연락 및 관련 링크. Publications 라벨에서 내부 /publications/로 이동한다. 외부 연구소 링크는 원문 목적지를 유지한다. |
| **People** | M.S. Students, Undergraduate, Alumni의 원문 분류·순서 유지. 이름이 행의 제목이다. 재학생은 데스크톱 3열, 태블릿 2열, 모바일 1열. 실사진은 폭 96px의 초상 슬롯, 얼굴이 잘리면 원비율을 유지한다. 이름 아래 원문 학위·Topic·연락 링크를 있는 만큼만 보여 준다. 사진이 없는 사람은 이름부터 시작한다. Alumni는 원문 학위·시기·진로를 한 줄씩 읽는 단일 목록이다. |
| **Photos** | 캡션에서 정규식 `\[(\d{4})\.`의 첫 캡처로 연도를 추출해 점프 링크와 연도 제목을 만든다. [2026.7]과 [2025.07]은 화면에서 원문 그대로다. 연도 안에서 앨범 순서와 동명 항목을 유지한다. 아래 앨범 규칙을 따른다. |
| **Contact** | 왼쪽 3열 제목, 오른쪽 최대 64ch 본문에 한국어 지원·협력 안내를 문단 단위로 보존한다. 이메일 원문은 선택·복사할 수 있는 mailto 링크로, 전화는 tel 링크로, 연구소 URL은 실제 외부 목적지로 제공한다. 모바일은 제목 → 원문 → 연락 순. 확인되지 않은 마감·요건·오시는 길·지도는 추가하지 않는다. |

헤더·푸터가 반복하는 연락 경로도 원본과 대조한다. 철자·이름 대소문자·날짜 표기·대학원 과정명을 일괄 정규화하지 않는다. 원본 이미지가 없을 때 AI 인물 또는 행사 사진을 생성하지 않는다.

## Home 하단

1. **Join Us.** 왼쪽 제목과 오른쪽 본문을 가진 다크 섹션이다. `site.join_us.description`의 첫 두 원문은 각각 문단으로, 세 번째 문자열은 Research Training 소제목과 5단계 순서 목록으로 표시한다. Foundations → First Research Project → Top-Conference Research Training → Student-Led Research → Research Leadership. 모바일에서는 단계를 위에서 아래로 읽는다. Target venues는 원문의 AI/ML 학회 행과 NLP 학회 행을 구분해 작은 화면에서만 자연 줄바꿈한다. Track A–D는 네 개의 원문을 순서대로 한 행씩 싣는다.
2. **한국어 뉴스.** 기본 닫힘 상태의 `details`와 `summary`에 수집된 `news.expanded.title`을 사용한다. `expanded.items`는 7개 문자열이며 그중 하나에 줄바꿈으로 구분된 두 Conference 소식이 들어 있다. 원문 경계에서 두 소식을 나눠 총 8건을 원래 순서대로 읽을 수 있게 한다.
3. **old.** 펼침 영역 바로 다음에 원문 라벨 `old`를 상시 표시하고 내부 `/news/archive/`로 연결한다. 접힌 뉴스를 열지 않고도 과거 54건에 접근할 수 있다.

## 메뉴 밖의 정적 페이지

| 경로와 진입점 | 레이아웃과 보존 단위 |
|---|---|
| `/publications/` · Professor → Publications | H1 아래 연도별 목록. 데스크톱 왼쪽 3열 연도, 오른쪽 9열에 논문 번호·제목 다음 줄에 저자·게재처를 둔다. 모바일은 연도 아래 단일 목록이다. 2024/2023/2022/2021년에 각각 3/4/3/1편, 총 11편이다. 원문 번호와 순서를 유지하고, 별도 문자열로 수집된 [1]의 저자·게재처를 같은 논문에 붙인다. |
| `/news/archive/` · Home → old | H1 다음에 2024–2021 연도 점프 링크를 둔다. 왼쪽 연도와 오른쪽 원문 뉴스 목록을 모바일에서 한 열로 합친다. 연도별 12/19/15/8건, 총 54건이다. 같은 내용이 반복돼도 원문 분류·날짜·순서를 유지한다. |

두 URL은 정적 빌드에서 직접 접속할 수 있고 배포 base를 따른다. 원본 YAML에는 기존 Google Sites 주소를 보존하고, 렌더 단계에서 두 링크의 목적지만 대응하는 내부 경로로 매핑한다. 상단 메뉴는 기존 다섯 개다.

## Photos 앨범

40개 앨범마다 `<figure>` 하나를 쓴다. 25개는 단일 사진, 나머지 15개는 2–5장 묶음으로 총 69장 중 44장을 담는다. 연도 안에서 단일 앨범은 3/2/1열로 배치하고, 여러 장짜리는 해당 행의 전체 폭을 쓴다. 다중 앨범 내부는 CSS Grid로 데스크톱 2열, 모바일 1열에 원본 순서대로 배치한다. 5장은 2+2+1로 흐른다. 모든 사진을 정적 HTML에 두며 JS 캐러셀은 사용하지 않는다. 각 앨범의 마지막 이미지 아래 8px에 원문 날짜·문구를 담은 `<figcaption>`을 한 번만 둔다. 이미지 고유 비율과 크기를 예약해 단체사진 얼굴을 보존하고 첫 화면 밖 사진은 지연 로드한다.

## 컴포넌트와 라운드 2 수락 기준

허용 단위는 제목, 문단, 가로 구분 행, 링크, 정보가 붙은 실제 사진, 단색 잉크 도판이다. 카드 중첩, 강조색 왼쪽 세로 바(2px 이상), 둥근 사각형 아이콘 타일, 보라색 그라데이션, 밀키한 배경(#F2F6F5 / #F6F8F7 / #F5F5F5 등)을 금지한다. 하단 작은 글자도 12px 미만 또는 4.5:1 미만이면 기각한다. 내부 파일명·경로·작업 상태명은 공개 HTML, 이미지 캡션, alt, 푸터에 싣지 않는다. 장식 히어로의 alt는 빈 문자열, 활동 사진 alt는 확인 가능한 장면만 기술한다.

정적 빌드 후 프로젝트 로컬 impeccable 검출기와 scripts/audit_gate.py를 실행한다. 일곱 경로를 320/390/768/1024/1440px에서 열어 긴 이름·URL의 줄바꿈, 메뉴의 키보드 개폐, 원본 질문·캡션 누락, 사진 자르기, 실제 푸터 대비를 확인한다. 200% 확대와 폰트 차단에서도 모든 링크에 접근 가능해야 한다. 프롬프트·이 문서·조사 노트는 정적 페이지에 복사하지 않는다.
