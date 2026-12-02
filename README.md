# Trustworthy AI Lab Website

한양대학교 ERICA 수리데이터사이언스학과 **Trustworthy AI Lab (정혜영 교수)** 공식 연구실 홈페이지 리디자인 및 정적 웹 구축 프로젝트.

## 목표

1. 기존 Google Sites(`https://sites.google.com/view/hye-young-jung/`)의 모든 텍스트·사진·링크 자산을 무손실 백업(`raw_backup/`)하고, 콘텐츠를 정형 데이터(`src/data/`)로 분리한다.
2. **운영비 0원** 정적 웹사이트(Astro → GitHub Pages / Cloudflare Pages 호환)로 구축해, 추후 교수님·후배가 `src/data/*.yaml` 한 줄만 수정해도 자동 재배포되게 만든다.
3. 최상위 AI 연구 기관 레퍼런스(`Arc Institute`, `Anthropic Research`, `ETH SRI`, `KAIST STAI`, `FAR.AI`, `Thinking Machines`)를 바탕으로 **AI Slop 0%**의 학술 에디토리얼 디자인(`DESIGN.md`)을 정립한다.
4. `Arc × Deep Teal` 시그니처 히어로 아트워크는 명확한 문제정의와 프롬프트 스펙을 수립한 뒤 GPT 이미지 생성으로 최종 제작한다.
5. 자연어 지침에 의존하지 않고 **기계적 차단 게이트(`scripts/audit_gate.py` + `impeccable detect`)**로 AI Slop, 저대비 하단 글자, 내부 파일명·경로 누출을 빌드 단계에서 차단한다.

## 디렉터리 구조

- `raw_backup/`: 기존 Google Sites 원본 HTML/텍스트/사진 무손실 아카이브
- `docs/`: 레퍼런스 심화 분석, `DESIGN.md`, 아트워크 문제정의·프롬프트 패키지, 원문 대조·표기 교정 제안서
- `src/data/`: 교수님·멤버·뉴스·사진·연구 분야 YAML/JSON 데이터
- `scripts/audit_gate.py`: 금지 CSS/색상·내부 경로 누출·WCAG 명암비/최소 폰트 실측 자동 게이트
- `STATUS.md`, `experiments.md`: 라운드별 진행 상태 및 워커 실험/감사 기록

## Round 1 기준선 실행

`npm ci` 후 Python Playwright 환경에서 `npm run build`를 실행한다. 빌드는 Astro 생성, Impeccable 검사, DOM 감사 게이트를 모두 포함한다. `python3 scripts/test_audit_gate.py`는 정상 빌드와 의도적 위반을 확인한다. 설치/하위 경로 설정/검사 한계는 [감사 게이트 안내](docs/audit_gate.md), 실제 결과는 [구축 보고서](docs/scaffold_gate_report.md)를 참조한다.

## 완성된 정적 사이트 실행

상단 메뉴는 `/`, `/professor/`, `/people/`, `/photos/`, `/contact/`이며 Professor의 Publications 링크에서 `/publications/`, Home의 아카이브 링크에서 `/news/archive/`로 이동한다. YAML 원본은 보존하고 승인된 표기 정리는 `src/lib/format.ts`와 각 페이지에서 처리한다. 실제 사진은 `src/assets/photos/`에서 Astro가 WebP로 최적화하고, 모든 폰트는 정적으로 제공한다. 폰트 라이선스는 `public/licenses/`에 있다.

```bash
npm ci
PATH="/home/jin/.venvs/web-tools/bin:$PATH" npm run build
PATH="/home/jin/.venvs/web-tools/bin:$PATH" npm run test:gate
PATH="/home/jin/.venvs/web-tools/bin:$PATH" npm run test:site
SITE_BASE=/trustworthy-ai-lab-site PATH="/home/jin/.venvs/web-tools/bin:$PATH" npm run build
SITE_BASE=/trustworthy-ai-lab-site PATH="/home/jin/.venvs/web-tools/bin:$PATH" npm run test:site
SITE_BASE=/trustworthy-ai-lab-site npm run preview
```

`SITE_BASE`는 Astro 자산·내부 링크·감사 서버에 같은 배포 경로를 적용한다. 기존 `BASE_PATH`도 호환한다. `npm run dev`로 로컬에서 열 수 있으며, 배포 시에는 생성된 `dist/`만 정적 호스트에 올린다. 서버·로그인·유료 API·외부 폰트 호출은 없다.
