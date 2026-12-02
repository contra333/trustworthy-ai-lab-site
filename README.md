# Trustworthy AI Lab Website

한양대학교 ERICA 수리데이터사이언스학과 **Trustworthy AI Lab (정혜영 교수)** 정적 웹사이트 레포지토리입니다.  
Astro 정적 빌드 + GitHub Pages(GitHub Actions)로 운영하며, 별도 서버나 유지비 없이 **운영비 0원**으로 동작합니다.

## 후배·관리자용 콘텐츠 수정 방법 (코드/설치 불필요)

`main` 브랜치에 변경 사항을 커밋하면 GitHub Actions([`.github/workflows/deploy.yml`](.github/workflows/deploy.yml))가 자동으로 빌드·검증 후 1~2분 안에 사이트를 다시 배포합니다. GitHub 웹 화면에서 연필(Edit) 버튼으로 아래 파일만 수정하고 Commit하면 됩니다.

- **뉴스 추가:** `src/data/news.yaml`
  - 홈 화면 상단 최근 소식은 `recent.items`, 전체 뉴스(`/news/`)는 `expanded.items`(2025~2026)와 `archive`(2021~2024)에 추가합니다.
- **연구 분야·진행 연구 수정:** `src/data/research.yaml`
- **교수님·학생·졸업생·논문 수정:** `src/data/people.yaml`
- **연락처·모집 문구 수정:** `src/data/contact.yaml`, `src/data/site.yaml`
- **사진 앨범 추가:**
  1. 사진 파일을 `src/assets/photos/` 폴더에 업로드합니다(GitHub 웹 `Add file` → `Upload files`).
  2. `src/data/photos.yaml` 맨 위에 날짜·캡션과 파일 경로를 추가합니다. 같은 앨범에 사진을 여러 장 넣으면 자동으로 좌우 슬라이드 캐러셀이 됩니다.

## 연구실 GitHub Organization으로 이전하는 방법

1. 무료 GitHub Organization(예: `hyu-tailab`)을 생성하고 교수님과 후배 계정을 `Owner`로 초대합니다.
2. 이 레포의 `Settings` → `General` → `Transfer ownership`에서 해당 Organization으로 이전합니다.
3. 레포 이름을 `<조직명>.github.io`로 바꾸면 `actions/configure-pages`가 자동으로 루트 경로(`/`)를 인식해 `https://<조직명>.github.io/`로 배포합니다(워크플로 수정 불필요).

## 페이지 구성

- 상단 메뉴: `Home` (`/`), `News` (`/news/`), `Professor` (`/professor/`), `People` (`/people/`), `Photos` (`/photos/`), `Contact` (`/contact/`)
- 추가 경로: `Publications` (`/publications/`, Professor 페이지에서 연결)
- 모든 폰트와 이미지는 정적으로 번들·최적화되며 외부 폰트나 유료 API를 호출하지 않습니다. 폰트 라이선스는 `public/licenses/`에 있습니다.

## 로컬 실행 및 검증

```bash
npm ci
# 기본 루트(/) 빌드 및 검증
npm run build
npm run test:site

# GitHub Pages 서브경로 배포 테스트
SITE_BASE=/trustworthy-ai-lab-site npm run build
SITE_BASE=/trustworthy-ai-lab-site npm run test:site
SITE_BASE=/trustworthy-ai-lab-site npm run preview
```

빌드(`npm run build`)에는 Astro 정적 생성, `impeccable detect`, 그리고 Playwright 기반 시각·접근성·경로 누출 게이트(`scripts/audit_gate.py`)가 포함되어 있습니다.
