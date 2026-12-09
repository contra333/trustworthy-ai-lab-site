# STATUS

- **단계:** 공개 배포 완료 · 교수님 피드백 대기 (다음 단계: 연구실 인수인계)
- **마지막 갱신:** 2026-12-09
- **공개 주소:** <https://contra333.github.io/trustworthy-ai-lab-site/> (`main` push 시 GitHub Actions가 빌드·검증 후 자동 배포)
- **완료 산출물 (`main`):**
  - **7개 정적 경로:** `/` (Home), `/news/`(아카이브 54건 포함), `/professor/`, `/people/`, `/photos/`(42앨범/74장), `/contact/`, `/publications/`(11편)
  - **디자인·콘텐츠:** `Arc × Deep Teal` (`docs/DESIGN.md`) + 벡터 메시 히어로(`src/assets/hero-mesh.png`) + 등고선 랩 로고 + 교수님 원문 보존(`src/data/*.yaml`)
  - **자산·폰트:** Fontsource 5종(Source Serif 4, Source Sans 3, IBM Plex Mono, Noto Serif KR, Pretendard) 자체 호스팅 + 사진 WebP 자동 최적화 (`raw_backup` 공개 경로 노출 0건)
  - **자동 검증 통과:** `impeccable detect` 0 findings + `audit_gate.py` 7페이지 × 5폭(`320/390/768/1024/1440`) 0 violations + `test_site.py`(42앨범/74사진, 11논문, 아카이브 뉴스 54건, 44px 터치 타깃, 키보드 메뉴, 폰트 차단/200% 확대) PASS
- **2026-12-09 변경:**
  - Photos에 `[2026.11] 연구실 만찬파티`(1장), `[2026.11] AACL-IJCNLP 2026`(4장) 추가 — 긴 변 2048px로 축소하고 촬영 정보(EXIF)를 제거한 사본 사용
  - Home 제목 확대(1405px 이상에서 60px), Professor 연락처·People Alumni·Contact의 얇은 가로선 삭제
  - 미세 조정 방식: Chrome 확장 Design Mode로 화면에서 고친 뒤 변경 내역을 에이전트에 전달해 `global.css`에 반영
- **알려진 제약 (인수인계 전 해결 필요):**
  - `scripts/test_site.py`가 앨범·사진·뉴스·논문 개수를 고정값으로 검사한다. 후배가 GitHub 웹에서 사진이나 뉴스를 추가하면 이 테스트가 실패해 배포가 막힌다.
  - 사진을 원본 그대로 올리면 용량이 크고 촬영 위치 정보가 공개 저장소에 남는다. 업로드 전 축소·정보 제거 절차가 README에 없다.
  - 저장소가 개인 계정(`contra333`) 소유다.
- **다음 할 일:**
  1. 교수님께 공개 주소 전달, 피드백 반영
  2. 위 제약 해결 후 연구실 GitHub Organization으로 이전 (`README.md`의 이전 절차)
