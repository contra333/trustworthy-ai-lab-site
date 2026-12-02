# 연구실 웹사이트의 정보 구조와 화면 관찰

2026-12-02 · Chromium / Playwright, CSS viewport 1440 × 900, 기본 확대. 아래 x는 뷰포트 왼쪽부터의 거리, 폭·글자 크기는 CSS px이다. 글꼴명은 computed font-family의 첫 후보이며 실제 글리프 파일의 식별 결과와 구분한다. 측정은 데스크톱 표본에 한한다. 각 기관에서 해당 기능을 가장 잘 보여 주는 공개 화면을 선택했다. 이 문서의 ‘적용’은 한양대 사이트를 위한 제안이다.

| 방문자의 질문 | 관찰한 화면 | 신뢰를 판단하는 데 쓰이는 단서 |
|---|---|---|
| 무엇을 연구하는가? | Arc Home, Anthropic Research, STAI Home | 질문 아래에서 연구 설명과 결과를 찾을 수 있는 위치 |
| 누가 책임지는가? | ETH SRI Professor | 같은 프로필 안에 있는 소속·약력·연락 경로 |
| 누구와 일하는가? | STAIR Team, STAI Members | 역할별 명단, 실제 인물과 이름의 대응 |
| 어떤 성과인가? | STAIR Papers, Arc Featured Research | 연도·저자·학술지·원문 식별자 |
| 실제 활동인가? | STAI Activities, FAR.AI Events | 사진·행사명·일시의 대응, 예정/기록 구분 |
| 어떻게 연락하는가? | STAI Contact 및 Openings, Thinking Machines Careers | 문의와 지원의 수신처, 대상별 진입점 |

## Arc Institute · 첫 화면과 연구 목록

첫 제목은 x48, 폭 660, Tiempos Headline 40px, 파랑 #0073E6. 다음 Featured Research 제목은 같은 x48, 폭 312, 같은 크기의 진한 남색 #0C2043이다. 첫 논문 이미지는 x538에서 시작한다. 이어지는 세 이미지의 크기는 168 × 216, y 시작점은 839, 1112, 1385였다. 섹션 표제는 왼쪽에 한 번만 두고, 독자의 시선은 오른쪽의 반복 행을 따라 내려간다. 각 행에서 발행월·저널, 분야 또는 연구실, 제목, 설명, 출판사 링크로 이어진다. 논문의 문맥과 도착지를 클릭 전에 판단할 수 있다. 적용할 요소는 이 두 읽기 축과 제목의 세리프다. Arc의 body 배경 #FBF8F2와 고유 서체는 이식 대상에서 제외한다. [Arc Home](https://arcinstitute.org/)

## Anthropic Research · 연구 주제에서 최신 글로

첫 연구 소개는 x80, 42.35px 산세리프, #141413. 주제별로 팀명·글 수·한 문장 설명이 묶인다. 다음에는 가로로 이어지는 대표 이미지(첫 요소 x507, 폭 918)가 있고 그 아래에 글 수, 필터, 정렬, 보기 전환과 개별 글의 분야·날짜·제목이 나온다. 분야를 아는 독자와 최신 결과를 찾는 독자의 진입점이 다르다. 한양대에서는 Home의 Research 질문과 Recent News 날짜 행으로 이 두 경로를 제공한다. 소규모 뉴스 목록에 캐러셀·검색·필터를 추가할 근거는 약하다. 관찰된 body #FAF9F5 대신 흰 바탕을 쓴다. [Anthropic Research](https://www.anthropic.com/research)

## ETH Zurich SRI · 책임 연구자

Martin Vechev 프로필에서 이름은 x94, 폭 823, 47px 검정(Raleway 우선), 직함은 x98, 14px #555555이다. 오른쪽 인물 사진은 x1006, 폭 230, 높이 306. 이메일·office가 약력보다 먼저 나오며 About me와 CV 경로가 같은 페이지에 있다. 연락하려는 독자가 장문의 약력을 훑을 필요가 없다. 정혜영 교수 화면은 이름·직함·소속·연락처와 오른쪽 실사진을 첫 묶음으로 두고, 원본의 Publications와 연구소 링크를 그 아래 노출한다. 이력·CV는 기존 공개 자료가 뒷받침할 때만 연결한다. [SRI 교수 프로필](https://www.sri.inf.ethz.ch/people/martin)

## KAIST STAI · 연구 질문, 구성원, 사진, 지원

- **Home.** x134에서 시작하는 52px 제목은 폭 796에 한정된다. PI 링크가 있는 설명과 지원 대상·진입 링크 다음에 Research와 Recent papers가 나온다. 한양대의 첫 제목도 정해진 질문 한 문장에 배정한다. [Home](https://stai-lab.org/)
- **Members.** Faculty가 먼저 나오고 Ph.D. Students의 140 × 140 인물 사진이 x199, 500, 801, 1102에서 시작한다. 이름 아래에 지위·연구 주제·외부 프로필이 반복된다. 한 행 안에서 다음 사람의 같은 필드를 찾을 수 있다. 한양대에서는 원본 학위 구분을 유지하고 실제 값이 있는 필드만 배치한다. [Members](https://stai-lab.org/members/)
- **Activities.** 첫 세 사진은 y266에서 x134/532/930, 모두 376 × 282다. 22px 간격의 3열에서 날짜와 행사명이 개별 사진에 연결된다. Social Activities에 이어 Invited Talks가 따로 등장한다. 한양대에는 연도별 원본 캡션이 있으므로 연도 제목과 사진·캡션의 결합을 채택한다. [Activities](https://stai-lab.org/activities/)
- **Contact / Openings.** Contact는 EMAIL과 ADDRESS 아래 각각 주소를 복사할 수 있고 주소는 영·한 두 줄이다. Openings는 접수 경로를 제일 먼저 밝힌 후 Postdoc·PhD·MSc 등으로 나눠 세부 절차를 연결한다. 독자가 수신처를 추측할 필요가 없다. 한양대 Contact에는 교수님이 실제로 안내한 대상·문의 경로만 싣는다. [Contact](https://stai-lab.org/contact/) · [Openings](https://stai-lab.org/opening/)

## Stanford STAIR · 인명록과 논문 목록

Team의 역할 제목은 중앙 폭 1000(x220), Barlow 25.6px 검정. 첫 PI 사진은 x633, 폭 175, Postdocs의 같은 크기 사진은 다음 그룹에서 x306/524/742/960으로 반복된다. 지위는 인물마다 큰 배지를 붙이지 않아도 그룹 제목으로 읽힌다. Alumni도 별도 역할 제목으로 찾는다. Papers는 동일한 x220에서 연도 → 논문 제목 → 저자열 → 매체·일자·DOI/arXiv 식별자를 반복한다. 연도를 한 번만 읽고 여러 편의 출처를 비교할 수 있다. 목록의 서지 형식은 참고하되 실제 수록 논문이나 개인의 저자 귀속을 이 사이트로 추정하지 않는다. [Team](https://stairlab.stanford.edu/team/) · [Papers](https://stairlab.stanford.edu/papers/)

## FAR.AI · 활동에 시간과 장소 부여

Home에서 Research·Events·Programs의 서로 다른 방문 목적을 분리한다. Events에서 44px 소개 제목(x48, 폭 520) 뒤에 Upcoming Events가 나오고 행사 제목(25.6px), 종류, 소개, 도시, 날짜를 읽을 수 있다. 이어 Recent Events가 시작된다. 도시와 날짜가 있어 같은 시리즈의 모임도 구별된다. 한양대 Photos는 기록물에 해당한다. 원본 날짜·제목을 이미지 아래 두고, 원본에 없는 행사 장소나 예정 일정은 만들지 않는다. [Home](https://www.far.ai/) · [Events](https://www.far.ai/events)

## Thinking Machines Lab · 좁은 읽기 폭과 지원 동선

Home의 중간 제목과 Careers의 첫 제목은 모두 x390, 폭 660이다. 흰 바탕 Home은 #282828의 23.2px GT America 계열 제목 아래 문단을 이어간다. Careers의 제목은 30px Iowan Old Style BT 계열, 부서 제목은 20px 산세리프이다. 첫 문단 다음에 부서·지역 필터와 직무·근무지 행이 온다. 긴 문장은 가운데 좁은 열에서 읽고 반복 정보는 짧은 행에서 찾는다. 우리 Contact는 같은 읽기 폭에 모집 문구와 실제 수신처가 들어갈 정도의 규모다. [Home](https://thinkingmachines.ai/) · [Careers](https://thinkingmachines.ai/careers/)

## 현행 사이트와의 대조

Home에는 세 연구 질문 외에 Application Areas, Current Research와 뉴스가 있다. Professor에 Publications 진입점이 있고, People은 M.S. Students·Undergraduate·Alumni로 구분된다. Photos에는 같은 월·같은 문구인 2025.06 한국통계학회 항목이 반복된다. Contact에는 한국어 지원 안내와 외부 연구소 링크, 연락처가 있다. 구현에서 사진·캡션 대응과 실제 링크 목적지는 수집 원본과 항목별로 대조해야 한다. 반복 문구나 대소문자 차이만으로 병합하는 것은 근거가 없다. [Home](https://sites.google.com/view/hye-young-jung/) · [Professor](https://sites.google.com/view/hye-young-jung/professor) · [People](https://sites.google.com/view/hye-young-jung/people) · [Photos](https://sites.google.com/view/hye-young-jung/photos) · [Contact](https://sites.google.com/view/hye-young-jung/contact)
