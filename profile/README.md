# 프로필 세팅 (bbibbi_around)

목표: 셀인 팁 → 인테리어 → 리빙템까지 소개하는 **리빙 크리에이터**.
참고 계정(사용자가 보여줌): chaezip.home(감성 사진·피드 통일·하이라이트 정리), pmirum_2(시리즈 번호 붙이기 "Ep.○", 협찬 표기).

## 지금까지 결정·제안 (사용자 확정 전)

### 프로필 텍스트 제안
- 이름 칸: `삐삐커플 | 셀프인테리어 · 리빙템` (검색 키워드 넣기, 특수문자 빼기)
- 소개글 (12-08 수정: 이모티콘 빼고 줄 구분선 넣기로 함, 안 1/안 2 선택 대기):
  ```
  구축 2bay 아파트, 30대 커플의 반셀프 인테리어
  · · ─ ·ʚɞ· ─ · ·
  셀인 순서·자재 구매처부터 리빙템까지 알려드려요
  . ₊ ⊹ . ⟡ . ⊹ ₊ .        ← 안 2에만 있음
  반셀프로 ○천만원 아낀 기록 ↓
  ```
  - 안 1(구분선 1개, 추천, 91자) / 안 2(구분선 2개, 약 110자). 한도 150자
  - ○천만원: 실제 금액 받기 전엔 숫자 넣지 않기
  - 사용자가 준 원래 구분선 `. ݁₊ ⊹ . ݁ ⟡ ݁ . ⊹ ₊ ݁.`의 `݁`(U+0741 시리아 문자 결합 기호)는 일부 기기에서 ◌/□로 깨질 수 있어 뺀 버전을 제안
  - `•ࡇ•`(ࡇ = 만다어 문자)도 같은 이유로 비추천 → 사용자가 빼 달라고 함
  - 현재 `협찬·광고 문의 ©bbibbi_around`의 "©"는 저작권 기호라 어색 → 소개글에서 빼고 이메일 연락처 버튼 추천
- 고정 3개: 공정 순서(16.5만) / 방산시장 구매처 / 리빙템 첫 콘텐츠
- 리빙템 전환: 셀인 3~4개 : 리빙템 1개로 섞다가 비율 올리기
- litt.ly 버튼 이름을 구체적으로 ("셀인 체크리스트", "구매처 모음")

### 릴스 커버 시안
- 1차 (`preview/cover_1~4.jpg`): 1 형광 키워드 / 2 블랙 칩+연두 헤드라인 / 3 시리즈 띠 / 4 미니멀 페이퍼
- 사용자: **"2, 4 같은 게 나은데 좀 더 감각적으로"**
- 2차 (`preview/v2_a~d.jpg`): A 에디토리얼 페이퍼 / **B 프로스티드 카드 (추천)** / C 아치 프레임 / D 풀블리드 매거진
- 사용자 선택 대기. 선택되면 1080×1920 템플릿으로 만들어 사진·제목만 바꿔 넣게 하기

### 하이라이트 커버 — ✅ 확정 (12-08)
- **베이지(V1 페이퍼) + 아이콘만.** 연두 포인트 점·영문 단어 모두 뺌
- 업로드용: `highlight/final_{1..5}.png` (1080×1920), 미리보기 `preview/hl_final.jpg`
- 다시 렌더: `node src/shot_hl_final.js` (`hl.html?final`, `?full=final-0..4`)
- 카테고리 순서 1~5: 셀인 순서 / 을지로·방산 / 자재·가격 / 리빙템 / Q&A (하이라이트 이름은 인스타에서 입력)
- 이전 시안 V1~V3(`highlight/v*_*.png`, `preview/hl_preview.jpg`)은 참고용으로 남김

## 파일

| 경로 | 내용 |
|---|---|
| `src/covers.html` | 1차 커버 시안 (`?c=1..4`) |
| `src/covers2.html` | 2차 커버 시안 (`?c=a..d`) |
| `src/hl.html` | 하이라이트 (미리보기 / `?full=v1-0` 업로드용 한 장) |
| `src/shot_hl_final.js` | 확정 하이라이트 렌더 (pretendard 폰트 필요 — 미리보기 라벨용) |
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
