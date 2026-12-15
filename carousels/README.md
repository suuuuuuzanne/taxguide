# 캐러셀 (bbibbi_around)

인스타 캐러셀(넘겨보는 여러 장 게시물) 작업 폴더. 사용자는 핸드폰으로만 작업 → 결과 PNG는 파일로 보내서 바로 저장하게 해요.

## 작업 순서

1. **기획** — 주제·대상·목표(저장/공유/팔로우) 정하기. 금액·세율·법 조항이 들어가면 **출처(법령·국세청·위택스 등)를 확인하고 `plan.md`에 링크** 남기기. 확인 못 한 숫자는 넣지 않아요.
2. **슬라이드 문구** — `carousels/<주제>/slides.json` 작성. 1장 = 표지(훅), 마지막 = 저장·공유 CTA. 한 장에 헤드라인 1 + 보조 3줄 이내.
3. **렌더** — `node carousels/template/render.js carousels/<주제>/slides.json` → `carousels/<주제>/out/01.png …` (1080×1350, 4:5). 사용자 확인 → 수정 → 다시 렌더.
4. **캡션** — `carousels/<주제>/caption.md`. 확정된 slides.json 문구를 근거로 작성(첫 줄 훅 · 정보 · CTA · 해시태그 5개 안팎). 세금 글엔 "정보 제공 목적, 세무 조언 아님" 표기.

## 규칙
- 한국어 해요체, 틀린 건 틀렸다고 말하기, 근거 없는 "최저가"·금액 단정 금지
- 사진은 원본 색 그대로(필터·색보정 없음). 협찬이면 #광고
- 스타일: home.and.peace 방향 — 밝은 뉴트럴, 박스·형광 최소, 굵은 고딕(Pretendard)

## 템플릿 (`template/`)

| 파일 | 내용 |
|---|---|
| `slide.html` | 디자인 (표지 / 본문 / CTA 3종) |
| `render.js` | Playwright로 PNG 렌더. `node render.js slides.json 3` = 3번 장만. 글이 아래 요소와 겹치면 ⚠ 경고 |
| `sample.json` | 샘플(6월 1일 과세기준일 초안 1·3·8번 장) → `out/01~03.png` |

폰트(git 제외) 받기:
```bash
cd carousels/template && npm pack pretendard @fontsource/gowun-batang @fontsource/dm-serif-display
mkdir -p pre f2/gb f2/dm && tar xzf pretendard-*.tgz -C pre && tar xzf fontsource-gowun-batang-*.tgz -C f2/gb && tar xzf fontsource-dm-serif-display-*.tgz -C f2/dm && rm *.tgz
```

색: 페이퍼 `#f4f1ec` · 린넨 `#e6ddd0` · 원목 `#c9b08f` · 월넛 `#8a6f55` · 먹색 `#2e2b28` (하이라이트 H1과 같은 팔레트)

### slides.json 쓰는 법

```json
{"slides":[
  {"type":"cover","kicker":"작은 윗줄","title":"큰 제목\n둘째 줄 ~~밑줄 강조~~","sub":"부제",
   "photo":"사진.jpg","pos":"50% 30%","fs":104,"y":300},
  {"type":"body","no":"02","title":"헤드라인","text":["문단"],
   "items":[{"t":"항목 **굵게**","small":"보조 설명","mark":"v"},{"t":"항목","mark":"x"}],
   "note":"아래 회색 상자 한 줄"},
  {"type":"cta","title":"마무리 문장","actions":[{"icon":"🔖","t":"저장"},{"icon":"↗","t":"공유"}],
   "disclaimer":"작은 고지 문구"}
]}
```
- 문구 안: 줄바꿈 `\n`, `**굵게**`, `==형광펜(원목색 밑줄)==`, 표지 제목만 `~~린넨 밑줄~~`
- `mark`: `v` 초록 체크 / `x` 빨강 X / 없으면 점
- 표지 변형 `style` (12-15, 레퍼런스 wooyea.house·naggyshome 스타일 참고):
  - `"label"` = 사진 + 아래 어두운 그라데이션 + 작은 색 라벨(`label`) + 흰 고딕 2줄, 왼쪽 아래 (A)
  - `"serif"` = 사진 + 가운데 작은 라벨 + 세리프 기울임 제목(고운바탕) + 영문 보조(`en`, DM Serif Italic) (B)
  - 라벨 색: `labelColor`/`labelText` (기본 A 분홍 `#f3c6cf`, B 연두 `#cfe8a6`, 뉴트럴은 `#e6ddd0`/`#2e2b28`)
  - 시안: `samples/cover-variants/out/01~04.png` (A-1 분홍 · A-2 린넨 · B-1 연두 · B-2 린넨). 사진은 저화질 임시, 문구는 예시
  - **12-15 사용자 결정: A-1(분홍 라벨)·B-1(연두 라벨) 둘 다 사용** → 기본값 그대로 쓰면 돼요(`labelColor` 안 넣기). 린넨 라벨(A-2·B-2)은 안 씀
- `photo` 있으면 표지가 사진 꽉 + 흰 글씨(home.and.peace 커버처럼), 없으면 페이퍼 배경
- `fs` 글자 크기, `y` 표지 제목 위치, `page` 쪽번호 직접 지정(`""`면 숨김)

## 캐러셀 목록

| 폴더 | 주제 | 상태 |
|---|---|---|
| (없음) | 첫 주제 대기 | |
