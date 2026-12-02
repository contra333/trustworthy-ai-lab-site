# Round 2 구현 및 검증

2026-12-02 · 작성: Codex (r2-build-sol worker)

기준 커밋 `b598646` 위에서 7개 경로를 구현했다. 원본 `src/data/*.yaml`에는 변경이 없다. 배포와 push는 하지 않았다.

## 구현 확인

| 경로 | 구현한 내용 |
|---|---|
| `/` | 6:6 히어로, 원문 연구 3축, Application Areas, Current Research 3개, Recent News 3건, 다크 Join Us, Training 5단계, venues 2줄, Track A–D, 접힌 한국어 뉴스 8건, 아카이브 링크 |
| `/professor/` | 7:5 소개·실사진, ASCII 직함, 연락처 dl, Publications 및 원본 연구소 링크 |
| `/people/` | 재학생 실사진 및 3/2/1열, 사진 없는 학부생, Alumni 단일 목록 |
| `/photos/` | 연도 점프, figure 40개, 사진 69장, 다중 앨범 15개 전폭 배치, 캡션 40개, 비율 보존 |
| `/contact/` | 원문 한국어 2문단, Email·Office·연구소 링크 |
| `/publications/` | 연도별 11편, 제목 아래 저자·게재처, 분리된 [1] 병합 |
| `/news/archive/` | 연도 점프, 2024–2021년 원문 뉴스 54건 |

B안: 7명 영문 이름의 대소문자·쉼표를 통일하고 GitHub 링크 라벨과 김진혁 이메일 연결을 정리했다. 교수 직함은 NFKC로 ASCII 표시하며 연락처를 구조화했다. 불필요 이모지를 제거하고 뉴스 8건을 분리했으며 아카이브 라벨과 사진 월 두 자리를 적용했다. DESIGN.md의 예전 원문 유지 지시와 다른 사진 월·old 라벨은 이번 명시적 승인 B안을 우선했다.

폰트는 5개 Fontsource 패키지에서 자체 호스팅하고 OFL 라이선스를 동봉했다. 실제 사진 73개는 원본과 바이트가 동일한 해시 파일명으로 별도 자산 폴더에 옮겼다. Astro Image가 사진·히어로 74개를 WebP로 제공한다. 공개 경로에 백업 폴더명은 포함되지 않는다.

## 실제 실행 결과

| 검사 | 결과 |
|---|---|
| `PATH="/home/jin/.venvs/web-tools/bin:$PATH" npm run build` | PASS, 7페이지, Impeccable 0 findings, DOM gate 0 violations |
| `SITE_BASE=/trustworthy-ai-lab-site PATH="/home/jin/.venvs/web-tools/bin:$PATH" npm run build` | PASS, 7페이지, Impeccable 0 findings, DOM gate 0 violations |
| DOM gate 폭 | 각 base에서 320 / 390 / 768 / 1024 / 1440px, 35개 페이지·폭 조합 실측 |
| `python3 scripts/test_audit_gate.py` | 5 tests, 227.743초, OK; 의도적 위반 59개 및 산출물 누출 fixture·정상 예외 검사 |
| 최종 서브패스 `AuditGateTests.test_clean_build` | 1 test, 22.240초, OK |
| `python3 scripts/test_site.py` (root 및 subpath) | 모두 PASS; 7경로×5폭, 가로 넘침 없음, 보이는 링크 최소 44×44px, 키보드 native 메뉴, 내부 링크 파일 존재 |
| 콘텐츠 검증 | 연구·Join Us·Contact·뉴스 원문, 앨범 40개/사진 69장, 논문 11편, 뉴스 아카이브 54건 PASS |
| 폰트 차단 + 200% 확대 | 두 base의 각 7경로에서 가로 넘침 없음 |
| 프로젝트 로컬 `impeccable detect --json --changed` | `[]`, exit 0 |
| `grep -r raw_backup dist/` | root 및 subpath 모두 0건 (grep exit 1: 일치 없음) |
| `git diff --check` | PASS |

YAML의 quoted multiline은 빈 줄을 단일 줄바꿈으로 파싱한다. 렌더 포맷터는 이를 기준으로 Conference 소식과 논문 제목/서지를 분리한다. `test_site.py`는 뉴스 8건 및 논문 11편의 비어 있지 않은 서지를 확인한다.

Impeccable의 정적 파일 스캔은 서브패스 CSS href를 로컬 파일로 잘못 해석했다. CSS를 Astro의 `inlineStylesheets: "always"`로 각 페이지에 포함해 실제 배포 경로를 바꾸거나 검사를 면제하지 않고 해결했다. 자산 URL·내부 링크·감사 서버는 같은 SITE_BASE를 사용하며 기존 BASE_PATH도 지원한다.

7페이지의 1440px·390px 캡처를 프로젝트 로컬 Impeccable shot으로 생성해 검토했다. 원본 사진 비율, 모바일 교수 소개→초상→연락 순서, 실제 한국어 Contact, 논문 제목/서지 분리와 아카이브 목록을 확인했다. 캡처와 실행 로그는 Git에서 제외된 `.cache/`에 보관한다.

## 남은 사항

구현·지정 게이트에는 남은 실패가 없다. 현재 dist는 `/trustworthy-ai-lab-site` 서브패스 산출물이며 미리보기에도 같은 SITE_BASE를 지정한다. 고정된 기존 의존성에서 npm audit 경고 6건(critical 1 / high 4 / low 1: Astro, js-yaml 및 전이 의존성)이 확인되었다. 이 작업에서는 호환성 변경을 동반하는 의존성 업데이트를 하지 않았다. 실제 호스팅 배포는 별도 작업이다.

Impeccable context는 프로젝트 훅 설정 문제도 보고했다. 지침에 따라 설정 복구나 전역 스킬 변경은 하지 않았다.
