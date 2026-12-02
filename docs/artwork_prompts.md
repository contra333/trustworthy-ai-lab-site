# 시그니처 히어로 · 신뢰 판단의 조건을 그리는 네 가지 방법

**제작 목적.** 방문자가 원문 질문 “When can we trust AI systems?”를 읽은 직후, 어디까지 판단할 근거가 있는지 눈으로 짚을 수 있게 한다. 실제 측정값·모델 성능·방법론의 결과를 표방하지 않는 편집 일러스트다. 각 영어 블록은 독립된 생성 요청이다.

**공통 배치.** 가로 2:1 마스터. 왼쪽 50%는 완전히 비우고 의미 있는 모든 요소를 x=55–94%, y=12–88%에 모은다. 마스터의 오른쪽 절반은 독립된 정사각형 도판이 된다. 웹에서는 이 크롭을 질문 옆에, 모바일에서는 질문 아래에 놓는다. 글자는 HTML에만 있다. 바탕과 가장자리는 #FFFFFF, 선과 면은 #111315와 #175E56, 중간색은 선 가장자리의 안티앨리어싱에만 허용한다.

## 1. 측량이 멈춘 지형도 · 1순위

**은유.** 등고선은 관측이 충분한 영역, 그 밖의 고립된 측량점은 낯선 입력이다. 선의 끝이 남기는 빈 공간은 근거 밖의 지형을 이어 그리지 않는 기권이다. 관측 범위와 결정의 한계를 같은 자국에서 읽을 수 있다.

```text
Make one 2:1 landscape editorial illustration for a university research lab. Draw a small survey of an imaginary hillside as seen from directly above. Use six to nine crisp, nested, irregular contour strokes in near-black #111315. At one side of the survey the strokes end at staggered open tips, leaving a visibly uncharted wedge. Across that wedge place just three isolated deep-teal #175E56 survey marks. No connecting guesswork. The gaps and the open tips must survive thumbnail size. Compose the entire survey inside the right half (x 55–94%, y 12–88%); the left half and all edges are blank pure #FFFFFF, continuous into a white webpage. Two flat inks only, no texture, shadows or gradients. No frame, axis, legend, letters, numbers, labels or signature. No glowing AI brain, neon globe, neural network, matrix digits or space scene. Deliver only the illustration.
```

**채택** · 오른쪽 크롭만 봐도 이어진 선, 멈춘 끝, 떨어진 표식 세 부분이 보인다. **기각** · 선이 전부 닫혀 지문처럼 보이거나 빈 구역에 장식선을 채운 경우. 같은 면적에서 점 수를 늘리기보다 열린 끝의 간격을 넓혀 다시 생성한다.

## 2. 어긋난 인쇄판 · 분포 이동

**은유.** 동일한 활판 무늬를 두 번 찍되 한쪽 끝의 정합만 어긋나게 한다. 학습 때의 규칙이 조건 변화 후에는 같은 위치를 설명하지 못하는 상황을 두 잉크의 간격으로 표현한다.

```text
Create a flat 2:1 landscape artwork like a carefully registered two-pass relief print. The motif is a short comb of eight broad, unevenly spaced parallel cuts with one distinctive notch. Print it once in #111315 and once in #175E56. Near the left end of the motif the impressions coincide; towards its right end a small rotation separates the same notches by a clearly visible gap. Show two recognizably related impressions, each continuous. Place the complete print at x 55–94%, y 12–88%. Leave the entire left half and perimeter absolutely white #FFFFFF. Use solid inks and hard edges; no blends, paper tint, chromatic glow or perspective. No letters, numbers, registration labels, caption, logo, brain, neural web, neon globe, matrix digits or cosmic scene. Output the artwork alone.
```

**채택** · 동일한 홈 두 개를 눈으로 따라가며 한쪽의 일치와 반대쪽의 어긋남을 가리킬 수 있다. **기각** · 전 영역을 같은 간격으로 복제해 그림자처럼 보이거나 인쇄 잔상에 제3색이 생긴 경우.

## 3. 멈춘 직조 · 기권

**은유.** 날실 몇 줄이 빠진 구간에서 씨실 하나가 다음 교차점 앞에 멈춘다. 빈틈을 임의로 메우지 않는 적극적인 선택이다. 구조를 지탱하는 실과 결정을 나타내는 실의 방향을 직각으로 분리한다.

```text
Draw an orthographic fragment of hand weaving for an academic editorial hero, wide 2:1 canvas. Use six vertical near-black #111315 warp strips with simple cut-paper over-under gaps. Three black horizontal weft strips establish the pattern. Leave a conspicuous break in the warp on the motif's right side. A single deep-teal #175E56 weft reaches the last supported crossing, then comes to a blunt, visible stop before the break. Leave the unsupported space untouched. No tangled loose yarn. Keep the whole fragment inside x 55–94%, y 12–88%, with the left half and every edge entirely pure white #FFFFFF. Use two opaque inks, bold strokes, no shading, textile background or gradients. No text, glyphs, numbers, branding, glowing brains, neural networks, neon globes, matrix or space imagery. Illustration only.
```

**채택** · 청록 씨실의 끝과 그다음에 교차할 수 없는 이유가 모두 보인다. **기각** · 일반 체크무늬, 회로 기판, 끊어진 실뭉치로 읽히거나 청록 실이 빈 구간을 건넌 경우.

## 4. 맞지 않는 표본틀 · OOD

**은유.** 평평한 표본 세 개는 동일한 실루엣의 홈에 들어간다. 낯선 표본은 비슷한 크기지만 모서리 형태가 달라 마지막 홈 바깥에 남는다. 색을 빼도 모양만으로 차이를 판단할 수 있다.

```text
Create a spare natural-history specimen study, viewed straight down, as a 2:1 university website hero. Arrange four separate thin near-black #111315 outline impressions in a compact arc, like recesses made by the same asymmetric seed shell. In three recesses nest matching black seed shapes with a narrow white rim. Keep the fourth outline conspicuously empty. Beside it place a single deep-teal #175E56 specimen of similar size with two unmistakable lobes that could not fit the recess. Make the mismatch visible in silhouette. Do not draw a tray, panels, boxes, arrows or labels. Confine the entire arrangement to x 55–94%, y 12–88%; pure #FFFFFF left half, background and outer edges. Two flat inks, no gradients or shadows. No writing, numerals, signature, glowing brain, neon globe, neural web, matrix or stars. Return artwork only.
```

**채택** · 회색조에서도 빈 홈과 두 갈래 표본의 윤곽이 달라 보인다. **기각** · 크기만 다른 같은 표본, 인물·생물 분류 등급표, 앱 아이콘 격자처럼 보이는 경우.

## 선택 절차

각 결과를 순백 페이지 위에서 오른쪽 정사각 320px와 160px로 줄여 확인한다. 네 모서리와 비어 있는 왼쪽에서 #FFFFFF인지 색을 찍어 보고, 책상 화면과 휴대폰에서 그림 가장자리가 흰 판처럼 드러나면 다시 생성한다. 작은 크기에서 의미가 사라지는 잔선, 판독 불가능한 글리프, 금지 이미지가 하나라도 있으면 제외한다. 최종 채택 전 원문 질문과 나란히 놓고 처음 보는 사람에게 “어디에서 판단을 멈췄다고 보이나요?”라고 묻는다.

**추천은 1안이다.** 연구실이 다루는 OOD와 기권을 한 장면에 담고, 흰 여백이 관측 범위 자체를 표시한다. 2안은 조건 변화, 3안은 기권, 4안은 낯선 입력 식별이 각각 더 직접적이다. 이 순위는 설계 판단이며, 생성 후 축소 가독성과 백색 접합부를 확인해 최종 결정한다.
