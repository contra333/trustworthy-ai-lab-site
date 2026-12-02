# 시그니처 히어로 · 신뢰 판단의 조건을 그리는 네 가지 방법

**제작 목적.** 방문자가 원문 질문 “When can we trust AI systems?”를 읽은 직후, 어디까지 판단할 근거가 있는지 눈으로 짚을 수 있게 한다. 실제 측정값·모델 성능·방법론의 결과를 표방하지 않는 편집 일러스트다. 각 영어 블록은 독립된 생성 요청이다.

**공통 배치.** 처음부터 1:1 정사각 독립 도판으로 생성한다. 중심에 모티프를 두고 사방에 약 12% 순백 여백을 확보한다. 원본 비율 그대로 넓은 화면에서는 질문 옆에, 모바일에서는 질문 아래에 놓는다. 글자는 HTML에만 둔다.

## 1. 측량이 멈춘 지형도 · 1순위

**은유.** 등고선은 관측이 충분한 영역, 그 밖의 고립된 측량점은 낯선 입력이다. 선의 끝이 남기는 빈 공간은 근거 밖의 지형을 이어 그리지 않는 기권이다. 관측 범위와 결정의 한계를 같은 자국에서 읽을 수 있다.

```text
Square 1:1 two-ink print of a hillside surveyed from directly above. Seven nested, irregular near-black contour strokes bend around the summit. On one flank their ends stop at staggered positions around an open wedge of flat pure white. Three small solid round deep teal dots sit apart inside that wedge. Give the open tips blunt ends and keep a clear gap between each tip and each dot. Keep the survey centered, with a generous pure-white margin of about 12% on every side.
Omit elevation numbers, compass markings and legends.
Nothing else in the image: no text, numerals, labels, frame or logo.
```

**채택** · 160px 정사각에서도 이어진 선, 멈춘 끝, 떨어진 표식 세 부분이 보인다. **기각** · 선이 전부 닫혀 지문처럼 보이거나 빈 구역에 장식선을 채운 경우. 같은 면적에서 점 수를 늘리기보다 열린 끝의 간격을 넓혀 다시 생성한다.

## 2. 어긋난 인쇄판 · 분포 이동

**은유.** 동일한 활판 무늬를 두 번 찍되 한쪽 끝의 정합만 어긋나게 한다. 학습 때의 규칙이 조건 변화 후에는 같은 위치를 설명하지 못하는 상황을 두 잉크의 간격으로 표현한다.

```text
Square 1:1 relief print on flat pure white. Cut a squat leaf-shaped woodblock with a scalloped edge, one triangular notch and three broad curved cuts. Stamp it in near-black, then pivot the same block slightly around its stem and stamp it again in opaque deep teal. The stems coincide while the two notches separate at the tip by the width of a cut. Where the impressions overlap, teal sits fully on top. Keep the print centered, with a generous pure-white margin of about 12% on every side.
No mixed third color; not a barcode, no digits.
Nothing else in the image: no text, numerals, labels, frame or logo.
```

**채택** · 동일한 홈 두 개를 눈으로 따라가며 한쪽의 일치와 반대쪽의 어긋남을 가리킬 수 있다. **기각** · 전 영역을 같은 간격으로 복제해 그림자처럼 보이거나 인쇄 잔상에 제3색이 생긴 경우.

## 3. 멈춘 직조 · 기권

**은유.** 날실 몇 줄이 빠진 구간에서 씨실 하나가 다음 교차점 앞에 멈춘다. 빈틈을 임의로 메우지 않는 적극적인 선택이다. 구조를 지탱하는 실과 결정을 나타내는 실의 방향을 직각으로 분리한다.

```text
Square 1:1 cut-paper weaving seen flat from directly above on flat pure white. Six near-black vertical strips interlace with three near-black horizontal strips. Crisp white slits show which strip passes over the next. Beside the last complete crossing, two vertical strips end early, leaving a wide opening. A single deep teal horizontal strip stops squarely at that last supported crossing. Make the blunt edge and the open space equally clear. Keep the cut-paper fragment centered, with a generous pure-white margin of about 12% on every side.
Omit loose yarn and fabric textures.
Nothing else in the image: no text, numerals, labels, frame or logo.
```

**채택** · 청록 씨실의 끝과 그다음에 교차할 수 없는 이유가 모두 보인다. **기각** · 일반 체크무늬, 회로 기판, 끊어진 실뭉치로 읽히거나 청록 실이 빈 구간을 건넌 경우.

## 4. 맞지 않는 표본틀 · OOD

**은유.** 평평한 표본 세 개는 동일한 실루엣의 홈에 들어간다. 낯선 표본은 비슷한 크기지만 모서리 형태가 달라 마지막 홈 바깥에 남는다. 색을 빼도 모양만으로 차이를 판단할 수 있다.

```text
Square 1:1 two-ink specimen study viewed from directly above on flat pure white. Repeat one asymmetric pebble outline four times in a shallow arc in near-black. In three outlines nest matching solid near-black pebbles with a narrow white rim. The fourth outline stays visibly empty. Beside it rests a deep teal pebble of similar size with two rounded lobes on one side. Its silhouette visibly exceeds the empty outline at the shoulder. Keep the group centered, with a generous pure-white margin of about 12% on every side.
The form is a water-worn stone, not a jigsaw puzzle piece.
Nothing else in the image: no text, numerals, labels, frame or logo.
```

**채택** · 회색조에서도 빈 홈과 두 갈래 표본의 윤곽이 달라 보인다. **기각** · 크기만 다른 같은 표본, 인물·생물 분류 등급표, 앱 아이콘 격자처럼 보이는 경우.

## 후처리 및 선택 절차

1. **색 정규화는 필수다.** 원본을 보관하고 사본을 sRGB 8비트로 변환한다. 투명한 입력은 흰색에 합성한다. R·G·B가 **모두 245 이상**인 픽셀은 #FFFFFF로 고정한다. 그 밖의 각 픽셀은 sRGB 세 채널의 제곱거리 합이 더 작은 잉크(#111315 또는 #175E56)로 매핑한다. 동률은 #111315로 정한다. 무손실 PNG로 저장하고 색상 집합이 세 지정색의 부분집합인지 검사한다. 투명본이 필요하면 정규화된 흰 픽셀만 투명하게 바꾼다.
2. **벡터 출력은 선택 사항이다.** 벡터화할 때는 정규화한 두 잉크별 마스크를 경로로 만들고 원본과 같은 정사각 viewBox와 여백을 유지한다. SVG는 `svgo`의 `removeMetadata` 플러그인으로 metadata를 제거하고 결과에서 metadata 요소와 편집기·로컬 경로 흔적이 없는지 확인한다.
3. **1안과 4안을 함께 비교한다.** 후처리한 두 도판을 같은 흰 바탕과 원문 질문 옆에 각각 320px와 160px로 표시한다. 1안은 열린 끝·빈 쐐기·고립점이 분리되어 보여야 한다. 4안은 색을 빼도 빈 홈과 맞지 않는 돌의 윤곽을 구별할 수 있어야 한다. 두 크기 모두에서 통과한 안 중 방문자가 처음 보고 판단 근거를 짚는 안을 고른다. 외곽에 얼룩이 생기거나 빛나는 뇌, 네온 지구본·신경망, 매트릭스 숫자, 우주 배경 또는 글리프가 끼어 있으면 기각한다.

**잠정 1순위는 측량이 멈춘 지형도다.** 관측 범위 밖의 입력과 그 앞에서의 기권을 한 장면에 담는다. 160px에서 등고선이 닫힌 무늬로 뭉치고 4안의 빈 홈과 돌은 구별되면 4안을 채택한다.

## 생성 후보 검토 · 2026-12-02

내장 image_gen으로 1안과 4안의 영문 프롬프트를 각각 한 번 실행했다. 두 원본은 1254 × 1254px이며, 정규화 PNG를 다시 열어 각각 지정된 RGB 3색만 포함함을 확인했다. 320px와 160px, 160px 회색조로 비교했다. 두 후보 모두 글자·숫자 혼입은 보이지 않았다.

- **1안 채택 권고.** 160px에서도 오른쪽으로 열린 등고선 끝과 흰 쐐기 안의 고립점 세 개를 셀 수 있다. 아래쪽 두 선이 한곳에서 합쳐지지만 쐐기와 점 사이의 간격은 유지된다.
- **4안 보류.** 160px 회색조에서도 흰 홈과 돌의 굴곡은 보인다. 다만 돌이 홈의 오른쪽 외곽선을 가려 두 윤곽을 끝까지 비교하기 어렵고, 두 갈래 중 하나는 작은 돌기로 읽힌다.
