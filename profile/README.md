# 프로필 세팅 (bbibbi_around)

목표: 셀인 팁 → 인테리어 → 리빙템까지 소개하는 **리빙 크리에이터**.
참고 계정(사용자가 보여줌): chaezip.home(감성 사진·피드 통일·하이라이트 정리), pmirum_2(시리즈 번호 붙이기 "Ep.○", 협찬 표기).

## 지금까지 결정·제안 (사용자 확정 전)

### 프로필 텍스트 제안
- 이름 칸: `삐삐커플 | 셀프인테리어 · 리빙템` (검색 키워드 넣기, 특수문자 빼기)
- 소개글 3줄:
  ```
  구축 2bay 아파트, 30대 커플의 반셀프 인테리어 🏠
  셀인 순서·자재 구매처부터 리빙템까지 알려드려요
  반셀프로 2천만원 아낀 기록 ↓
  ```
  - "2천만원"은 실제 금액 확인 필요
  - 현재 `협찬·광고 문의 ©bbibbi_around`의 "©"는 저작권 기호라 어색 → 소개글에서 빼고 이메일 연락처 버튼 추천
- 고정 3개: 공정 순서(16.5만) / 방산시장 구매처 / 리빙템 첫 콘텐츠
- 리빙템 전환: 셀인 3~4개 : 리빙템 1개로 섞다가 비율 올리기
- litt.ly 버튼 이름을 구체적으로 ("셀인 체크리스트", "구매처 모음")

### 릴스 커버 시안
- 1차 (`preview/cover_1~4.jpg`): 1 형광 키워드 / 2 블랙 칩+연두 헤드라인 / 3 시리즈 띠 / 4 미니멀 페이퍼
- 사용자: **"2, 4 같은 게 나은데 좀 더 감각적으로"**
- 2차 (`preview/v2_a~d.jpg`): A 에디토리얼 페이퍼 / **B 프로스티드 카드 (추천)** / C 아치 프레임 / D 풀블리드 매거진
- 사용자가 레퍼런스 3장 제공(오늘의집 피드, 본인 블로그형 커버 2장) → "이런 느낌으로도, 트렌디하게"
- 3차 (`preview/v3_e~g.jpg`, 원본 9:16 한 장씩 `v3_*_full.jpg`): E 매거진 피드(사진 꽉+흰 글씨 2줄+해시태그) / F 블로그 포스트 왼쪽 정렬 / G 블로그 포스트 가운데 정렬(연도·얇은 큰 제목·동그란 프로필·사진 2장)
  - 사진은 사용자가 준 블로그형 커버 캡처에서 잘라낸 것(`src/u_*.jpg`) — 해상도 낮음, 실제는 원본으로. 제목·해시태그는 예시 문구
- A~G 중 선택 대기. 선택되면 1080×1920 템플릿으로 만들어 사진·제목만 바꿔 넣게 하기

### 하이라이트 커버
- `preview/hl_preview.jpg`, 업로드용 `highlight/v{1,2,3}_{1..5}.png` (1080×1920)
- 카테고리 순서 1~5: 셀인 순서 / 을지로·방산 / 자재·가격 / 리빙템 / Q&A
- V1 페이퍼(추천) / V2 블랙+연두 / V3 연두 바탕
- 영문 단어는 실제 크기에선 거의 안 읽힘 → 빼는 안도 가능

## 파일

| 경로 | 내용 |
|---|---|
| `src/covers.html` | 1차 커버 시안 (`?c=1..4`) |
| `src/covers2.html` | 2차 커버 시안 (`?c=a..d`) |
| `src/covers3.html` | 3차 커버 시안 (`?c=e..g`, `&full=0..2` 원본 9:16 한 장). 렌더: `node src/shot4.js` |
| `src/hl.html` | 하이라이트 (미리보기 / `?full=v1-0` 업로드용 한 장) |
| `src/shot*.js` | Playwright 렌더 스크립트 (`node src/shot2.js` 등, 결과는 src/ 안에 생김) |
| `src/f*.jpg` | 배경용 임시 사진 — `reels/bangsan/storyboard.jpg`에서 잘라낸 저화질 컷. 실제 커버는 원본 사진으로 |

## 폰트 (git 제외, 다시 받기)

`src/` 안에서 npm 패키지를 풀어 쓰는 구조예요. 렌더 전에:

```bash
cd profile/src
npm pack @fontsource/black-han-sans pretendard
mkdir -p bhs pre && tar xzf fontsource-black-han-sans-*.tgz -C bhs && tar xzf pretendard-*.tgz -C pre
mkdir -p f2 && cd f2 && npm pack @fontsource/gowun-batang @fontsource/dm-serif-display
for t in *.tgz; do n=${t%.tgz}; mkdir -p $n && tar xzf $t -C $n; done
```

계정 실제 폰트(HS집토끼, 나눔스퀘어, Strenuous)는 `reels/fonts/`(git 제외)에 있던 것 — 사용자에게 다시 받으면 교체.
