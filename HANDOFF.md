# 인수인계 — 《꼬마베이스볼》 (`Dot-baseball`)

> 기준 **v1 · 2026-12-01 · 라이브 `?v=1`**
> 저장소 `https://github.com/hojin8811-dev/Dot-baseball` · 브랜치 `main` = GitHub Pages 루트.
> 이 문서는 "바로 이어서 개발"용 요약본이다. **작업을 시작하기 전에 이 파일부터 읽고**, 작업을 마치면 아래 §7 규칙대로 이 파일을 갱신한다.

---

## 1. 한눈에

| 항목 | 내용 |
| --- | --- |
| 무엇 | **모바일 세로형 픽셀 야구 웹게임**. 원형 토큰(도트싸커 FM 2D 클래식 방식)으로 선수를 그리고, 구종을 골라 1이닝을 진행한다. |
| 현재 버전 | **v1** — 1이닝 시범 경기 (v1 첫 라이브 빌드) |
| 라이브 | `https://hojin8811-dev.github.io/Dot-baseball/` (캐시 버스터 `?v=1`) |
| 화면 | **390×844 세로** 고정 기준 (`#app` max-width 390, max-height 844) |
| 기술 | **정적 HTML 하나 + `assets/` PNG.** 빌드 도구·프레임워크·번들러·외부 CDN 없음. Canvas 2D 60fps |
| 배포 | `main` push → GitHub Pages(Source: `main` / `/ (root)`) 자동 반영. CI·워크플로 없음 |
| 검수 | `LD_LIBRARY_PATH=/workspace/.libs python3 tools/live_check.py [URL]` — 390×844에서 콘솔 오류 0 · 가로 넘침 0 · 404 0 |
| 원본 | `baseball_proto/index_dot.html`(시안 단계 파일)을 이 저장소의 `index.html`로 옮기고 표기만 다듬은 것이 v1 |

---

## 2. v1에 들어 있는 것

- **원형 토큰**: 금테 베벨 + 팀 컬러 링(청룡고 네이비 `#1d3c78` / 적룡고 크림슨 `#8b2323`) + 선수 얼굴 일러스트 원형 크롭 + 방향 촉. 등번호·포지션 한자 칩은 뺐다.
- **얼굴 칩 13종 / 카드 초상화 8종** — `FULL_PORTRAIT`(6명) 매핑, 나머지는 `FACE_POOL`에서 배정. 하단 타자·투수 카드는 그 선수의 초상화.
- **투수 3자세**(세트→와인드업→릴리즈), **타자 스윙**(초승달 배트 호 잔상 + 임팩트 링), **포수 미트 링**, 야수·주자 60fps 이동·잔상·먼지.
- **구종 4개**: 직구 145 / 슬라이더 128 / 커브 112 / 체인지업 131km/h (`PITCHES`). + `승부`(정면 승부) · `작전`(주루 지시) 토글.
- **경기 흐름**: 1회초(청룡고 공격) → 1회말(적룡고 공격) → 3아웃씩 6아웃이면 종료 오버레이(`다시하기`).
- **자동 진행**(`btnAuto`)·**일시정지**(`btnPause`), 1줄 중계 자막, 옻칠 목판 HUD·전광판·관중석 깃발.
- 팀·선수는 전부 오리지널 가상(청룡고 3타자 + 투수 권우성 / 적룡고 3타자 + 투수 강민재).

---

## 3. 파일 구조

```
Dot-baseball/
  index.html               # 게임 전체 (HTML+CSS+JS 한 파일, 약 1,950줄)
  assets/                  # index.html이 실제 로드하는 21장만
    face_blue_pitcher.png  face_blue_bat.png  face_blue_b2/b3/f1/f2.png      (192×192)
    face_red_pitcher.png   face_red_bat.png   face_red_b2/b3/f1/f2/f3.png    (192×192)
    portrait_batter_blue.png  portrait_batter_blue_v1.png  portrait_batter_blue_v2.png
    portrait_batter_red.png   portrait_batter_red_v1.png   portrait_batter_red_v2.png
    portrait_pitcher_blue.png portrait_pitcher_red.png                       (320px)
  preview/                 # v1 검수 스크린샷 (v1_idle.png · v1_play.png …)
  tools/live_check.py      # 헤드리스 검수 스크립트 (Playwright, 390×844)
  README.md  HANDOFF.md  .nojekyll
```

`assets/src/`(원본 jpg)·미사용 `face_blue_f3`·`batter_*`/`fielder_*`/`pitcher_*` 칩 스프라이트는 **v1에 넣지 않았다**(index.html이 로드하지 않음). 필요해지면 그때 추가한다.

### index.html 안의 구획 (`/* ── N. */` 주석 기준)

| 구획 | 내용 |
| --- | --- |
| CSS 1~250줄 | header · scoreboard · stage · cards · action buttons. 색은 `:root` 변수(금색·옻칠·팀 컬러) |
| 0~1 | 유틸(`clamp`·`$`) · `TEAMS`(팀·타순·투수 능력치) |
| 2 | `SPR_FILES` + `loadSprites()` — **여기 배열에 넣은 파일만 로드**한다 |
| 3~4 | 무대 좌표 `GEO`(마운드·베이스·펜스) · 배경 캐시(하늘·산·관중석·잔디·흙·파울라인) |
| 5~6 | 게임 상태 `st` · HUD 갱신 |
| 8~13 | 이펙트 · 베이스 좌표 · 시퀀스 엔진 · 투구 계획/판정 · 투구 실행 · 타격/타구/수비/주루 |
| 14~16 | 볼카운트 · 플레이 종료/이닝 전환(`nextHalf`) · `requestAnimationFrame` 업데이트 루프 |
| 17 | 렌더(`draw()`) — `bgCache` 1회 드로우 후 토큰·공·이펙트 |
| 토큰 블록 | `drawTokens()` · `moveTrails()` · `drawToken()` — 금테·팀 링·얼굴 크롭·방향 촉 |
| 말미 | 조작 버튼 리스너 · 자동 진행 · 시작 호출 |

검수 훅: `window.__G`(게임 상태 미러, `release()`), `window.SPRITES`, `window.STATE` 등 디버그용 전역이 열려 있다. 지우지 않는다.

---

## 4. 최근 변경 내역

### v1 — 2026-12-01 · 첫 라이브 빌드
- `baseball_proto/index_dot.html`(원형 토큰 시안)을 이 저장소의 `index.html`로 이관하고, 표기를 다듬었다.
  - `<title>` `꼬마베이스볼 · 원형 토큰 시안` → **`꼬마베이스볼 · v1`**
  - 헤더 부제 `8강전 · 원형 토큰 시안` → **`v1 · 1이닝 시범 경기`**
  - 종료 오버레이 문구 `1이닝 프로토타입은 여기까지입니다` → **`1이닝 시범 경기는 여기까지입니다`**
- `assets/`에서 **index.html이 실제 로드하는 21장만** 추려 넣고(1.8MB), `assets/src`·임시 이미지·미사용 칩 스프라이트는 제외.
- `tools/live_check.py` 새로 작성 — 390×844 헤드리스로 콘솔 오류·가로 넘침·이미지 404·깨진 이미지·로드된 스프라이트 수를 한 번에 확인하고 `preview/`에 스크린샷을 남긴다.
- `README.md` · `HANDOFF.md` · `.nojekyll` 추가, GitHub Pages(`main` / `root`) 활성화.
- **라이브 검수 2026-12-01 통과**(390×844 헤드리스, `?v=1`): HTTP 200 · 콘솔 오류 0 · 가로 넘침 0(`scrollWidth 390`) · HTTP 404 0 · 깨진 이미지 0 · `assets/` 21장 전부 200. 라이브 스크린샷 `preview/v1_idle.png` · `preview/v1_play.png`.
- 같은 날 로컬에서 **자동 진행 1이닝 완주** 확인(123초, 4:0, 종료 오버레이 정상, 오류 0).

> **배포 권한 메모** — 픽클 GitHub 연결은 저장소 **읽기/쓰기·push는 되지만** ① 새 저장소 생성(`createRepository`)과 ② Pages 활성화(`POST /repos/{owner}/{repo}/pages`)가 `403 Resource not accessible by integration`으로 막힌다. v1에서는 저장소 생성과 Settings → Pages 설정을 배호진 님이 직접 했고, 이후 push·검수는 자동으로 처리됐다. 다음 저장소를 만들 때도 같은 순서(사용자가 빈 저장소 + Pages On → 픽클이 push·검수)가 필요하다.

---

## 5. 개발 규칙 (이 저장소)

1. **정적 HTML 유지** — 프레임워크·번들러·외부 CDN·폰트 링크를 넣지 않는다. `index.html` 하나와 `assets/`만으로 동작해야 한다.
2. **기준 해상도 390×844 세로** — `#app`의 `max-width:390px; max-height:844px`와 `100dvh` 구조를 깨지 않는다. 새 UI는 이 폭에서 가로 스크롤이 0이어야 한다.
3. **새 이미지는 `assets/`에 넣고 `SPR_FILES`에도 등록**해야 로드된다. 안 쓰는 파일은 넣지 않는다.
4. **표기** — 화면 문구는 한국어. 버전 표기는 `vN`(`?v=N` 쿼리와 같은 번호). 시안/프로토타입 같은 임시 표현은 라이브 빌드에 남기지 않는다.
5. **오리지널만** — 실존 학교·구단·선수·엠블럼을 쓰지 않는다.
6. **배포** — `main`에 push하면 Pages가 자동 반영된다(수십 초). 반영 확인은 `?v=N`을 올려 캐시를 피한다. 새 저장소를 만들거나 Pages를 처음 켜는 일은 앱 권한 밖이므로(위 메모) 사용자에게 요청한다.
7. **검수 필수** — 배포 후 `tools/live_check.py`를 **라이브 URL**로 돌려 콘솔 오류 0 · 가로 넘침 0 · 404 0을 확인하고 `preview/`에 스크린샷을 남긴다. 배호진 님은 폰에서 라이브 주소로 확인하므로, 보고에는 항상 `?v=N` 라이브 링크와 스크린샷을 붙인다.

---

## 6. 다음 후보 (v2)

- 3이닝·9이닝 확장, 공수 교대 연출, 라인업·투수 교체
- 선수 수집(카드 등급·선수별 일러스트) — 꼬마일레븐식 성장·수집
- 수비 시프트·도루·번트 같은 작전 심화, 구종별 타자 반응 세분화
- 사운드(Web Audio 합성, 외부 음원 없이) — 《Dot-soccer》 v17 방식 참고

---

## 7. `HANDOFF.md` 필수 갱신 규칙

1. **이 프로젝트 작업은 현황을 묻지 말고 이 `HANDOFF.md`를 먼저 읽고 시작한다** — 버전·파일 구조·규칙을 파악한 뒤 착수.
2. **작업을 마치면 같은 커밋에서 이 파일의 "현재 버전"(§1)과 "최근 변경 내역"(§4)을 반드시 갱신한다.** 라이브 URL·`?v=N`·검수 결과도 함께 맞춘다.
3. 파일 구조(§3)가 바뀌었으면 구조 표도 같이 고친다. `README.md`의 버전·미리보기 링크도 같은 커밋에서 맞춘다.
4. 버전을 올릴 때는 `?v=N` 쿼리·README·HANDOFF의 번호를 모두 같은 값으로 맞춘다.
