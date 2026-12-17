# ALL_DOCS — 모든 .md 파일 합본 (12-17)

각 파일은 `===== 파일: 경로 =====` 로 구분. 원래 위치에 다시 나누려면 이 경로대로 저장.

## 목차
- START_HERE.md
- CLAUDE.md
- HANDOFF.md
- SKILLS.md
- PC_SETUP.md
- .claude/skills/reel-caption/SKILL.md
- blog/bangsan-legrand.md
- carousels/README.md
- drafts/instagram-0601-carousel.md
- plan/calendar.md
- plan/pillars.md
- profile/README.md
- reels/bangsan/caption.md
- reels/bangsan/cuts.md
- reels/bangsan/dm.md
- reels/bangsan/narration.md
- reels/bangsan/narration_user.md
- reels/bangsan/narration_v2.md
- reels/bangsan/notion_draft.md
- reels/bangsan/subtitles.md
- reels/bangsan/subtitles_final.md
- reels/bangsan/subtitles_user.md
- reels/siotu/narration.md
- reels/siotu/photos.md
- reels/siotu/subtitles.md
- share/README.md



===== 파일: START_HERE.md =====

# START HERE — PC에서 새로 시작할 때 이 파일부터

이 폴더는 인스타 계정 **@bbibbi_around**(반셀프 인테리어·생활 정보) 콘텐츠 작업 모음이에요.
클라우드 세션(12-03~12-17)에서 한 작업을 PC에서 이어가기 위한 안내예요.

## 1. Claude에게 처음 할 말
> START_HERE.md, CLAUDE.md, HANDOFF.md 순서로 읽고 이어서 해줘. 시오튜 릴스 마무리부터.

- `CLAUDE.md` = 규칙(한국어, 틀리면 틀렸다고, 색보정 금지, 라이브 원속도, 근거 없는 최저가 금지, 자막 색 기준, HANDOFF 갱신)
- `HANDOFF.md` = 전체 진행 상황·스타일 값·빌드 방법·다음 할 일·진행 기록 (**가장 중요**)
- `SKILLS.md` = 세션별로 쓰는 스킬
- `PC_SETUP.md` = PC에 필요한 프로그램과 설치 명령
- `ALL_DOCS.md` = 모든 .md 파일을 하나로 합친 것 (파일 하나만 옮길 때용)

## 2. 폴더 지도
| 폴더 | 내용 |
|---|---|
| `reels/siotu/` | **진행 중** 시오튜(하남 타일·욕실 쇼룸) 릴스 — '셀프 인테리어 필수코스'. build.py / script.json / narration.md / subtitles.md / photos.md |
| `reels/bangsan/` | 완료: 방산시장 르그랑 숨은 판매처 릴스. `final/bangsan_final.mp4`, caption.md, dm.md, subtitles_final.md |
| `reels/template/` | 자막 색 조합 5개(`caption_colors.json`), 릴스 안전영역 템플릿 |
| `reels/fonts/` | 폰트 (git 제외 — 아래 3번) |
| `profile/` | 프로필 소개글·릴스 커버·하이라이트 커버 |
| `carousels/`, `drafts/`, `plan/`, `blog/`, `share/` | 캐러셀·초안·콘텐츠 계획·블로그·공유자료 |
| `.claude/skills/reel-caption/` | 캡션 작성 스킬 |

## 3. git에 없는 파일 (직접 넣어야 함)
| 넣을 위치 | 파일 | 어디서 |
|---|---|---|
| `reels/fonts/Ajaseu-Bold.ttf` | 아자스체 (시오튜 자막 폰트) | 함께 보낸 zip 안 / 구글 드라이브 루트 '아자스체B.ttf' |
| `reels/siotu/media/voice_raw.wav` | 나레이션 11줄 녹음 | 함께 보낸 zip 안 |
| `reels/siotu/media/live_part1~3.mov` | 라이브 합본 3개(12-14 채팅으로 보낸 '2026-12-14_08:18:23_video' 3개, 순서대로) | 폰 / 드라이브 '시오튜' 폴더 |
| `reels/siotu/media/v0747.mov` `v0749.mov` `v0773.mov` | 아이폰 원본 IMG_0747·0749·0773 | 폰 / 드라이브 '시오튜' 폴더 |
| `reels/siotu/media/live_all.mov` | live_part1~3 이어 붙인 것 | PC_SETUP.md 3번 명령으로 만듦 |
| 나머지 폰트 | 감다살체·떡상체·OkDanDan·BMKkubulim·조선100년체 등 | 구글 드라이브 루트 |
| `reels/bangsan/media/` | 방산 원본 | 방산은 완료라 필요 없음 |

## 4. 지금 상태 (12-17)
- 시오튜 영상: 19컷 34.9초, 렉·번진 띠 제거 완료, 앞 1.5초 비움(제목 자리), 나레이션 11줄 + 아자스체 자막(색 조합 5번 화이트+하늘, 타이핑·페이드업·슬라이드 애니메이션)
- **남은 일**
  1. 마지막 두 줄 나레이션 녹음 받아 넣기: "저장해두고 인테리어 전에 꼭 들러보세요" / "위치 궁금하면 댓글에 '쇼룸' 남겨주세요" → `script.json`의 `voice.lines`에 추가(녹음 파일·구간·컷 번호) → `REUSE=1 python build.py`
  2. 캡션: reel-caption 스킬, 확정 `subtitles.md` 기준, 댓글 키워드 '쇼룸', 가게 이름은 영상에서 안 말함
  3. '쇼룸' 댓글 DM 정보 (방산 `dm.md` 형식 참고)
  4. 제목 텍스트·BGM은 사용자가 직접 넣음
- 방산 릴스는 완료. 캡션·DM·노션 공유 페이지까지 끝

## 5. 빌드 명령 (reels/siotu 에서)
```
python build.py              # 전체 (10~15분): 컷 → 렉 제거 → 음성·자막
set REUSE=1 && python build.py   # 윈도우: 자막·음성만 다시 (1분)
```
결과: `reels/siotu/build/siotu_voice.mp4` (자막·음성), `siotu_clean.mp4` (자막 없음)



===== 파일: CLAUDE.md =====

# CLAUDE.md

작업을 시작하기 전에 **`HANDOFF.md`를 먼저 읽으세요.** 진행 상황, 규칙, 스타일 값, 빌드 방법, 다음 할 일이 모두 거기 있어요.

작업이 끝나면 `HANDOFF.md`의 "1. 전체 그림", "7. 다음 할 일", "8. 진행 기록"을 갱신하고 같이 커밋하세요.
새 프로젝트(새 릴스 등)를 시작하면 `reels/<프로젝트>/` 폴더를 만들고 HANDOFF.md에 섹션을 추가하세요.

- 답변은 한국어, 틀린 건 틀렸다고 분명히 말하기
- 색보정 금지(원본 색), 라이브포토 원속도, 근거 없는 "최저가" 단정 금지
- 자막 색은 `reels/template/caption_colors.json`의 5개 조합 중 선택하거나 거기서 파생 (HANDOFF 3번)
- 세션별로 쓸 스킬은 `SKILLS.md` 참고
- 캡션은 reel-caption 스킬(`.claude/skills/reel-caption/SKILL.md`)로, 확정된 `subtitles.md`를 근거로 작성



===== 파일: HANDOFF.md =====

# 작업 인계 노트 (bbibbi_around 인스타 작업)

> 이 파일 하나로 어디서든 이어서 작업할 수 있게 정리한 문서예요.
> 다른 세션·다른 도구(클로드 앱, 다른 AI, 사람)에 넘길 때 **이 파일을 그대로 주면 돼요.**
> 작업이 끝날 때마다 맨 아래 "진행 기록"과 "다음 할 일"을 갱신해요.

- 저장소: `suuuuuuzanne/taxguide`
- 작업 브랜치: `claude/instagram-agent-skill-connect-k6k3al`
- 마지막 갱신: 2026-12-10

---

## 1. 전체 그림

| 작업 | 상태 | 위치 |
|---|---|---|
| 세금 가이드 페이지 오류 수정 | ✅ 완료 | `index.html` |
| 6월 1일 과세기준일 캐러셀 + 캡션 초안 | ✅ 초안 완료 (금액 표는 재확인 필요) | `drafts/instagram-0601-carousel.md` |
| 릴스 템플릿 (인스타 안전영역) | ✅ 완료 | `reels/template/cover.html` (`?guide=1`로 안전영역 표시) |
| 방산시장 르그랑 릴스 | ✅ **최종 확정(12-13)** — BGM은 사용자가 인스타 앱에서 | `reels/bangsan/final/bangsan_final.mp4`, 자막 `reels/bangsan/subtitles_final.md` |
| 방산시장 릴스 캡션 | ✅ 최종 영상 기준 짧은 버전(12-13), 가격 비교 없음 | `reels/bangsan/caption.md` |
| 방산시장 네이버 블로그 글 | ✅ 완성본(12-13, 최종 자막 기준) → 빈칸(상호·전화 게시·영업시간·릴스 링크·금액·사진 매칭, 협찬 아님 확정) 채운 뒤 사용자가 직접 업로드 | `blog/bangsan-legrand.md` (블로그 세션) |
| 방산시장 노션 페이지 (블로그 대체 공유용) | 🔄 구성 초안 완료 → 최종 자막·캡션 받으면 노션 비공개 초안 생성 (노션 전용 세션) | `reels/bangsan/notion_draft.md` |
| 캐러셀 제작 (캐러셀 전용 세션) | 🔄 작업 방식·템플릿(표지/본문/CTA, 1080×1350) 완료, 12-15 표지 A-1(분홍 라벨+그라데이션+고딕)·B-1(연두 라벨+세리프) 확정 → 첫 주제 대기 | `carousels/` (README에 순서·사용법) |
| 시오튜 릴스 (셀프 인테리어 필수코스) | 🔄 사용자 음성 11줄 + Paperlogy 자막 넣음(`build/siotu_voice.mp4`, 앞 1.5초 비움). 마지막 2줄(저장해두고…/위치 궁금하면 '쇼룸'…) 재녹음 대기 | `reels/siotu/build/siotu_clean.mp4`, `reels/siotu/narration.md`, 썸네일 시안 `reels/siotu/cover/out/` (A~F 선택 대기) |
| 인스타 스킬 연결 | Social Media Skills ✅ / Posty ⏸ OAuth 필요 | 아래 5번 |
| 팔로워 공유자료(리드마그넷)·댓글/DM 응대 문구 | 🔄 형태(노션 공개 페이지 추천)·키워드→DM 템플릿·자동 DM 방법·link-in-bio 정리, 아이디어 3개 제안 → 사용자 선택 대기 (**공유자료 세션**) | `share/README.md` |
| 프로필 세팅 (소개글·릴스 커버·하이라이트) | 🔄 **프로필 세션 하나가 전부 담당** (12-10 커버 세션 통합). 소개글 ✅ 확정(home.and.peace형) / 하이라이트 손그림(색연필·수채화·크레파스) 선택 대기 / 릴스 커버 템플릿 ①·② 완료 → 사용자 확인·집 사진 대기 | `profile/` (README에 결정 내용) |
| 콘텐츠 기획 (기둥·주간 캘린더·레퍼런스 분석·성과 점검) | 🔄 기둥·4주 캘린더 **초안** → 사용자 확인 대기 (**기획 총괄 세션**) | `plan/pillars.md`, `plan/calendar.md` |

## 2. 작업 방식 (정해진 규칙)

1. **영상 먼저, 캡션은 나중.** 영상 세션이 자막을 영상 길이에 맞춰 확정 → `subtitles.md` 생성 → 캡션 세션이 그걸 근거로 캡션 작성.
2. 사용자가 자기 편집본을 주면 **그 영상을 그대로 쓰고 자막만 얹어요** (컷·순서·소리·색 유지).
3. **캡션은 별도 세션**이 `.claude/skills/reel-caption/SKILL.md`(reel-caption 스킬)를 따라 써요.
   캡션에 **주제 · 목적(CTA) · 정보성 · 어그로(첫 줄)** 4가지가 다 들어가야 해요.
3. **색보정 안 함.** 원본 색 그대로. (아이폰 P3 → BT.709 변환만 정확하게)
4. **라이브포토는 원래 속도 그대로.** 늘리거나 마지막 프레임 정지·확대 금지.
5. **나레이션 없음** (목소리는 필요하면 사용자가 따로 줌). 음악은 인스타 앱에서 사용자가 추가.
6. **사실만.** 가격 비교 근거 없이 "최저가"를 단정하지 않기. 협찬이면 #광고 표기.
7. 사용자는 틀린 게 있으면 틀렸다고 바로 말해 주길 원해요.

## 3. 계정 릴스 스타일 (사용자 본인 릴스에서 측정한 값, 1080×1920 기준)

| 요소 | 값 |
|---|---|
| 큰 키워드 | HS집토끼 Black, 136px, 검정 테두리 12px, 위치 top 320px. 첫 장면 형광연두 `#d4ff00`, 그 외 노랑 `#ffe600` |
| 첫 장면 훅 문장 | 나눔스퀘어 EB 70px, 흰색 + 회색 테두리, top 515px |
| 일반 자막 | 나눔스퀘어 B 50px, 흰색 + 얇은 검정 테두리·그림자, top 535px, 한 줄 |
| 워터마크 | `BBIBBI_AROUND`, Strenuous 30px, 흰색 55% 투명도, top 1430px |
| 편집 | 효과 없는 컷 전환, 박스·카드·블러 없음. 사진은 고정 화면(확대 효과 없음) |
| 길이 | 25~30초 |

- 처음 받은 안전영역 가이드(자막 922px)와 다르게, 실제 계정 릴스처럼 자막을 위쪽(약 570px)에 둬요.
- 레퍼런스: 사용자 계정 릴스 화면녹화 2개 (도배 편). 로그인·비밀번호는 받지 않아요. 화면녹화나 저장 영상으로 받아요.


### 자막 색 조합 (12-17 사용자 지정, 앞으로 기준) — `reels/template/caption_colors.json`, 미리보기 `caption_colors.jpg`
| # | 본문(base) | 포인트(point) | 테두리(stroke, 파생) | 쓰임 |
|---|---|---|---|---|
| 1 | FFF6E6 | E4ECAA | 3E4512 | 크림+연두: 내추럴·우드·식물 |
| 2 | FFFFFF | FFD65C | 4E3D09 | 화이트+옐로: 정보·가격·꿀팁 |
| 3 | FFF4EB | FFB8C8 | 4E0918 | 아이보리+핑크: 감성·소품 |
| 4 | F3F1EB | C6F45C | 384B0C | 웜그레이+라임: 트렌디·비교 |
| 5 | FFFFFF | A9E5FA | 0C3B4B | 화이트+하늘: 욕실·타일·물 |
- 본문 줄 = base, 훅 줄·핵심 단어 = point, 테두리 = point 색상 유지·명도 17%(HLS), 그림자 = stroke 50%
- 새 조합은 base는 흰~아이보리 유지, point만 같은 파스텔 명도·채도에서 색상만 바꿔 파생

## 4. 방산시장 릴스 (`reels/bangsan/`)

**주제 (12-07 변경):** 방산시장 삼원전기보다 저렴한 숨은 르그랑 판매처 — 에스피전기, 서울 중구 을지로33길 36 (방산시장), T. 2265-3933

### 파일

| 파일 | 설명 | git |
|---|---|---|
| `build_user.py` + `script_user.json` | **현재 기준.** 사용자가 직접 만든 라이브 편집본(`media/user_edit_fixed.mov`, 24.7초 30fps — 멈춘 프레임 제거본)에 **자막(Paperlogy 7Bold 52px / 훅 8ExtraBold 68px)과 사용자 음성만** 얹음. 원래 영상 소리·큰 키워드·워터마크 없음 → `build/bangsan_user_sub.mp4`, `subtitles_user.md`. 실행: `cd reels/bangsan && python3 -I build_user.py` | ✅ |
| `build_v2.py` | 사진·라이브 소재로 직접 편집하는 빌드 (사용자 편집본 이전 방식) | ✅ |
| `script_v2.json` | 장면·자막·키워드 구성 (이것만 고치면 영상이 바뀜) | ✅ |
| `subtitles.md` / `.srt` | 빌드할 때 자동 생성되는 자막 타임라인 | ✅ |
| `storyboard.jpg` | 자막 한 줄당 한 컷, 번호 = subtitles.md 행 번호 | ✅ |
| `cuts.jpg` / `cuts.md` | 컷별 소재(LIVE/사진)·시간, 빨간 칸 = 없는 장면 | ✅ |
| `missing.json` | 없는 장면 목록 (cuts.jpg 빨간 칸) — 받으면 지우기 | ✅ |
| `caption.md` | 캡션 (캡션 세션이 관리) | ✅ |
| `build.py` | 공용 함수 + 나레이션 버전 빌드 (`script.json`) | ✅ |
| `narration.md` | 녹음용 대본 (나레이션 버전, 현재 안 씀) | ✅ |
| `script_silent.json` | 예전 큰 제목 버전 (안 씀) | ✅ |
| `media/user_edit_fixed.mov` | **현재 기준 영상.** 사용자 원본 자체에 같은 프레임 반복(렉처럼 보임)이 50곳 있었음 → ① 컷 중간 반복 프레임은 빼고 `minterpolate`(mci)로 움직임 보간해 원속도 유지 → `user_edit_smooth.mov` ② 컷 직전 라이브 끝 멈춤 12프레임(6.2, 7.1–7.2, 8.8–9.0, 11.0, 12.2, 21.2s)은 삭제(-0.4초) ③ 끝에 마지막 프레임 0.2초 유지. (음성 배치 규칙은 script_user.json `voice.note`) 검증: 반복 프레임 0개 (scratchpad fdiff.py: 108×192 흑백 평균차 <0.3) | ❌ |
| `media/user_edit_cfr.mov` | 사용자 편집본 2파트를 **재인코딩으로 30fps 고정** 이어붙인 것. `-c copy`로 이은 `user_edit.mov`는 이음매(10.2s) 타임스탬프가 깨져 끊겨 보였음 → 쓰지 말 것. 만드는 법: `ffmpeg -i 파트1 -i 파트2 -filter_complex "[0:v]fps=30,setpts=PTS-STARTPTS[a];[1:v]fps=30,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0,format=yuvj420p[v]" -map "[v]" -c:v libx264 -crf 10 -color_range pc -colorspace bt709 media/user_edit_cfr.mov` | ❌ |
| `media/` | 원본 사진(p*.jpg)·라이브(v*.mov). 구글 드라이브 '릴스용/에스피전기' 폴더가 원본 보관처. v0523s.mov = v0523(삼원전기 앞)을 간판만 남게 잘라 행인 얼굴 제외, 라이브포토 5개(v0171, v0173, v0655, v0659, v0667.mov) | ❌ 용량·개인정보로 제외 |
| `build/` | 중간 파일, 결과 `build/bangsan_v2.mp4` | ❌ |

- 안 쓰는 소재: `p0669`·`v0667`(미래상사 — 에스피와 무관, 사용자 지시로 제외), `p0524`(르그랑 진열판 — 바닥이 타일이라 에스피 매장인지 불확실, 확인 대기).
- 규칙: **에스피전기와 상관없는 이미지는 쓰지 않음** (비교 대상 삼원전기 장면만 예외).
- 구글 드라이브 커넥터로 파일 다운로드 가능 (도구 결과가 파일로 저장됨). 단, 사용자가 올린 파일은 커넥터로 삭제 불가(canTrash=false).
- 라이브포토가 0.5~1.8초로 짧아요. 사진 앱에서 공유 → "비디오로 저장"하면 3초짜리를 받을 수 있어요 (요청해 둠).

### 빌드 방법

```bash
cd reels/bangsan
TEXT=0 python3 -I build_v2.py   # 자막 없이 영상만 (워터마크는 유지), subtitles.md는 '제안'으로 생성
python3 -I build_v2.py          # 자막까지 넣은 최종본 → build/bangsan_v2.mp4 + subtitles.md/.srt + storyboard.jpg
# ZOOM=0.06 을 붙이면 사진에 천천히 확대 효과 (기본 0 = 고정)
```

필요한 것:
- `ffmpeg` (zscale 필터 포함 빌드), `node` + `playwright`(크로미움), `python3` + Pillow
- `reels/fonts/` (git 제외) 에 아래 파일:
  - 사용자 제공 (12-16부터 구글 드라이브 루트에 있음: 아자스체B, 감다살체, 떡상체, OkDanDan, BMKkubulim, 조선100년체 등): `Strenuous-Black.otf`, `HSJiptokki-Black.ttf` 외 여러 개
  - 공개 무료 폰트: `GmarketSansBold.woff`, `GmarketSansMedium.woff`, `NanumSquareB.woff`, `NanumSquareEB.woff`, `Paperlogy-7Bold/8ExtraBold/9Black.woff2`
- `reels/bangsan/media/` 원본 소재 (사용자에게 다시 받기)
- 사진은 먼저 `build/p*.png`로 변환해야 해요: EXIF 회전 적용, Display P3 → sRGB (PIL ImageCms), 세로 1210×2150 크롭.

### 색 처리 (중요)
- 사진: P3 ICC → sRGB 변환 후 `scale=out_color_matrix=bt709:out_range=tv`
- 라이브포토: `zscale=primariesin=smpte432:matrixin=170m:transferin=709:rangein=full:primaries=709:matrix=709:transfer=709:range=limited`
- 출력 태그: `-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv`
- 검증: 출력 프레임과 원본 사진의 같은 영역 평균 RGB 차이 1~4 이내 확인함.

### 현재 구성 (26.3초) — 자세한 건 `subtitles.md`
훅(르그랑 진열장) → 저장 유도 → 방산시장 골목(라이브 3개 연속) → 간판 → 이전 안내문 → 화살표 → 가게 도착(주소) → 내부 진열 → "비교" → 저장 CTA

## 4-2. 시오튜 릴스 (`reels/siotu/`)

- 주제: 욕실 리모델링 전에 가볼 하남 타일·도기·욕실 쇼룸 '시오튜'(Siotu). 소재 = 드라이브 '시오튜' 폴더(사진 67, 영상 8. 10MB 넘는 영상 5개는 사용자가 채팅으로 보냄)
- `script.json`: 컷 순서·길이(영상은 원속도 구간, 4번째 값=가로 크롭 위치), 자막([컷 번호, 컷 안 오프셋, 문구])
- 컷 이름 `L` = 라이브 합본(`media/live_all.mov`, live_part1~3를 30fps로 이어 붙인 것). caps가 비면 자막 없는 영상만 만듦. 렉 제거 자동
- `build.py`: `cd reels/siotu && python3 -I build.py` → `build/siotu_clean.mp4`(자막 없음, 무음 트랙) / `build/siotu_sub.mp4`(Paperlogy 자막) / `subtitles.md`
- 색: 사진 P3→sRGB(ICC 변환), 영상 zscale smpte432→709 (방산과 같음). 크롭만, 색보정 없음
- `photos.md`: 사진·영상 한 줄 설명 (컷 고를 때 참고)
- 첫 자막 1.5초부터 (앞은 제목 자리). 근거 없는 '하남 최대'·'예약 없이' 등은 안 씀
- 라이브 가장자리 '번진 띠' 검사: 프레임 가장자리 열의 가로 변화량이 안쪽의 25% 미만인 폭(scratchpad 스크립트, 다음엔 build.py에 넣을 것)
- 영업시간은 출처마다 다름 → 영상·캡션에 넣지 말 것
- 썸네일(릴스 커버) 12-15 시안: `cover/cover.html` + `node reels/siotu/cover/render.js` → `cover/out/A_home·B_label·C_label.png` (`_guide`=그리드 3:4 잘림선, git 제외). 글씨는 `reels/template/cover.html` 인스타 안전영역(빨간 칸) 밖 + 그리드 3:4 안 — 확인 이미지 `cover/out/guide_check.jpg`. 처음 시안(12-15)은 3:4만 보고 만들어 B·C 제목이 아래 캡션 영역과 겹쳤음 → 위로 140px 올려 수정. A=①제목형(복도 p0745), B=캐러셀 A-1형 분홍 라벨(p0745), C=같은 형(욕실 부스 p0751). 사진은 드라이브 원본 → P3→sRGB 변환만, 색보정 없음(`cover/*.jpg`, git 제외 — 드라이브에서 다시 받기). 폰트는 `carousels/template/pre`

## 5. 도구·연결 상태

| 도구 | 상태 | 비고 |
|---|---|---|
| Social Media Skills 플러그인 | ✅ 설치됨 | 캡션·훅·릴스 대본 등 스킬 |
| Posty (예약 게시) | ⏸ | claude.ai 커넥터 설정에서 사용자가 OAuth 로그인해야 함 |
| reel-caption 스킬 | ✅ 저장소에 있음 | `.claude/skills/reel-caption/SKILL.md` |
| MeloTTS (무료 한국어 TTS) | 이전 세션 컨테이너에만 설치 (지금은 안 씀) | python 3.11 venv, unidic·NLTK 데이터·python-mecab-ko 필요 |
| 깃허브 앱 | ✅ 연결됨 | |
| 영상 스킬 (ffmpeg-skill·hyperframes·rea-video·youtube-watch·ghost-editor) | ✅ 환경 "기본값" 설정 스크립트로 새 컨테이너마다 설치 (12-10 승인) | 세션별 스킬 지도: `SKILLS.md` |
| 영상 스킬 (ffmpeg-skill·hyperframes·rea-video·youtube-watch·ghost-editor) | ✅ 환경 "기본값" 설정 스크립트로 새 컨테이너마다 설치 (12-10 승인) | 세션별 스킬 지도: `SKILLS.md` |

### 검토한 깃허브 오픈소스 (2026-12 TOP10)
- **last30days** (mvanhorn/last30days-skill): 훅 리서치에 유용. 인스타·틱톡은 유료 ScrapeCreators API 키 필요 → 키 생기면 설치.
- **AutoClip** (zhouxiaoka/autoclip): 긴 영상 → 쇼츠. 긴 브이로그 찍으면 사용 검토.
- **superpowers** (obra/superpowers): 코딩용. "후보 여러 개 → 선택 → 점검표" 방식만 캡션 스킬에 반영.
- 나머지(커서, 스티치, 어파인, 디자인 엠디, CLI 애니씽, 다이어그램, 오르카, 포르마): 인스타 작업과 무관해서 미적용.

## 6. 세션

| 세션 | 역할 |
|---|---|
| 이 세션 (`session_01WRngj3pdhC47c6D4B4vcs5`) | 영상 편집·자막 |
| 하위 세션 "인스타 캡션 작성 — 방산시장 르그랑 릴스" (`session_01WRngj25tQkkqLw6NqkgwMs`) | 캡션 작성 전용 |

| 공유자료 세션 (`session_01WRngj2AdQwbpf2ZAJ8vzy4`) | 팔로워 공유자료(리드마그넷)·댓글/DM 응대 문구 전용. `share/` 관리. 비밀번호 안 받음, 자동 DM은 공식 기능/ManyChat만 |
| 블로그 세션 (`session_01WRngj2Vt3ernsywKFUBYXg`) | 네이버 블로그 글 작성 (업로드는 사용자). 조율 세션(`session_01WRngj33nggdET5GhU55Eh8`)이 최종 자막·캡션을 보내면 완성 |

| 기획 총괄 세션 (`session_01WRngj2BnMyJ6Y4NL3VFzwj`) | 콘텐츠 기둥, 주간 게시 캘린더, 레퍼런스(바이럴) 영상 분석, 성과 점검. 무엇을 언제 만들지 정하고 각 세션에 작업 지시를 씀 (`plan/`) |
| 캐러셀 세션 (`session_01WRngj1PgT7TevXcwrjbFE3`) | 캐러셀 기획·문구·이미지 렌더·캡션 (`carousels/`) |

모든 세션이 같은 브랜치에 푸시해요. 푸시 전에 `git fetch` + `merge`.

---

## 7. 다음 할 일

- [ ] (사용자) PC로 옮기기: `PC_SETUP.md` 따라 설치·파일 배치 후 PC에서 `claude` 실행
- [ ] 시오튜 썸네일 A~F 사용자 선택 → 문구 수정 반영
- [ ] 시오튜: 12·13번 재녹음 받으면 script.json voice.lines에 추가 → `REUSE=1 python3 -I build.py` → 캡션(reel-caption, 댓글 '쇼룸') → DM 정보
- [ ] 노션 페이지(팔로워 공유용, `reels/bangsan/dm.md`) 사용자가 '웹에 게시' 켜고 공개 링크를 DM 문구에 넣기. 영업시간 등 확인되면 페이지에 추가
- [ ] (보류) 나레이션 수정본 `narration_v2.md` — 사용자가 기존 나레이션으로 확정해서 안 씀. 나중에 다시 만들 때 참고
- [ ] 캐러셀: 사용자에게 첫 주제 받기 → `carousels/<주제>/` 기획·slides.json·렌더 (캐러셀 세션)
- [ ] 캐러셀 템플릿 샘플(`carousels/template/out/01~03.png`) 사용자 확인 → 디자인 수정
- [ ] 공유자료: 사용자가 아이디어 ①르그랑 가이드 / ②잔금일 체크리스트 / ③셀인 타임라인 중 선택 → 노션 비공개 초안(①은 노션 세션과 조율) (`share/README.md`)
- [ ] 공유자료: 댓글 키워드 확정(`르그랑`/`잔금`/`셀인`), 자동 DM 방식(수동+빠른 답장 vs ManyChat) 사용자 결정
- [ ] 기획: `plan/pillars.md`·`plan/calendar.md` 초안 사용자 확인 (보유 공정 소재, 방산 가격 근거 없이 게시 여부, 인사이트 캡처) → 확정 후 각 세션에 작업 지시
- [ ] 블로그: `blog/bangsan-legrand.md` 맨 아래 '남은 빈칸' 6개 채우고 사용자가 네이버에 업로드 (가격 수치 줄은 12-13 삭제, 체감 표현만 남김)
- [ ] 노션 페이지: 조율 세션이 최종 자막·캡션 보내면 `notion_draft.md` 기준으로 노션 비공개 초안 생성 → 링크 공유. 전화번호 게시 여부·구매 품목/가격 확인 필요
- [ ] 새 버전 확인(Paperlogy 자막, 음성만, 끊김 수정) → 사용자가 BGM·제목 텍스트 직접 추가
- [x] 영상 최종 확정되면 조율 세션(session_01WRngj33nggdET5GhU55Eh8)에 send_message로 알리기 — 블로그 세션 session_01WRngj2Vt3ernsywKFUBYXg(`blog/bangsan-legrand.md`), 노션 세션 session_01WRngj4GcPFQdNNTMyoVMXo(`reels/bangsan/notion_draft.md`): 최종 영상 경로·브랜치·커밋, caption.md 경로, 자막 전문, 빈 값(가격 ○○ 등)
- [ ] 음성 버전 확인: 15.5–17.8s 무음 2.2초(문 장면), '주문해주십니다' 말투, 마지막 문장이 영상 끝(24.9s)에 딱 붙음
- [ ] 릴스 커버: 템플릿 ①·② 사용자 확인 + 밝은 집 사진 받기 → 고정 3개 커버 제작 (`node profile/src/cover.js`, 프로필 세션)
- [ ] 프로필: 이름 칸 확정, 하이라이트 선택 (베이지 확정판 / H1~H3 / 손그림 색연필·수채화·크레파스 / 단색 원 C1~C3 / 집 사진 커버)
- [ ] 사용자 편집본 위 자막(subtitles_user.md) 확인 → 수정 반영
- [ ] 사용자 편집본 3.25–3.75s 삼원전기 컷에 행인 얼굴 노출 — 블러 여부 확인

- [ ] 드라이브 중복 3쌍(IMG_0660, 0661, 0666 각 2개) 사용자가 직접 정리
- [ ] 삼원전기 사진·라이브 추가 받기 (사용자가 '삼원상사'라고도 씀 → 정확한 상호 확인)
- [ ] IMG_0524 진열판이 어느 가게인지 확인

- [ ] cuts.jpg 빨간 칸 소재 받기: 가격 근거(가격표·영수증)

- [ ] 자막 제안(subtitles.md) 사용자 확인 → 수정 반영 후 `python3 -I build_v2.py`로 자막 넣기
- [ ] "삼원전기보다 저렴" 근거: 같은 제품 두 가게 가격(영수증·견적·사진) 확보. 실명 비교라 근거 필수
- [ ] 캡션(사용자 편집본 기준, 12-08) 사용자 수정: `○○원` 자리를 실제 가격으로 채우기 — 근거 없으면 비교 줄 빼고 첫 줄 대안 A/C 사용

- [ ] 사용자 피드백: 라이브포토 원속도 버전(26.3초) 확인
- [ ] 라이브포토 전체 길이(비디오로 저장) 받으면 장면 다시 구성
- [ ] "최저가" 근거: 인터넷가 vs 매장가 실제 비교 금액 받기 → 장면·캡션 추가
- [ ] 영상 첫 자막 "숨은 최저가 판매처 아세요?"의 "최저가": 근거 생기면 유지, 아니면 "숨은 판매처"로 수정 (캡션은 이미 뺌)
- [ ] 캡션 확인 필요 사항: 협찬 여부, 댓글 DM 대응, 전화번호, 영업시간·휴무일
- [ ] 음악은 사용자가 인스타 앱에서 추가
- [ ] Posty OAuth (사용자)
- [ ] 6월 1일 캐러셀: 금액 표 위택스·세무사 확인 후 게시

## 8. 진행 기록 (최신이 위)
- **12-15** (프로필 세션) 하이라이트 믹스 시안 M1~M4 (화이트+라이트우드 인테리어 기준) → `profile/highlight/mix_*.png`
- **12-15** (캐러셀 세션) 사용자 레퍼런스(손글씨 Before/After 커버, epik 피드 캡처) 보고 시오튜 썸네일 추가 시안: D 손글씨(나눔펜)+작은 부제+'저장 필수★' 흰 스티커 / E 고딕 제목+키워드 노란 박스 / F 글자별 연두 박스 라벨+개구체 제목. 안전영역 확인 `cover/out/guide_check2.jpg`. 폰트 `carousels/template/f2/np`·`gg`(git 제외, npm pack @fontsource/nanum-pen-script @fontsource/gaegu)
- **12-15** (프로필 세션) 하이라이트 C1 단색 원을 4개로 축소(을지로·방산+자재·가격 → 자재·구매처) → `profile/highlight/color4_*.png`, 3개안 확인 대기
- **12-15** (프로필 세션) 하이라이트 단색 원 시안 C1 뉴트럴/C2 포인트/C3 파스텔 → `profile/highlight/color_*.png`
- **12-15** (캐러셀 세션, 사용자 직접 요청) 시오튜 릴스 썸네일 시안 3개: ①제목형 1 + 캐러셀 A-1 라벨형 2 (드라이브 IMG_0745·0751) → `reels/siotu/cover/`
- **12-15** (프로필 세션) 소개글 확정: home.and.peace형 3줄 (`⋆｡˚`)
- **12-15** (캐러셀 세션) 사용자 결정: 캐러셀 표지 A-1(분홍 라벨)·B-1(연두 라벨) 둘 다 사용, 린넨 라벨판은 안 씀
- **12-15** (캐러셀 세션) 프로필 세션 전달(레퍼런스 wooyea.house·naggyshome) 반영: 표지 변형 `style:"label"`(색 라벨+아래 그라데이션+흰 고딕 2줄)·`style:"serif"`(라벨+고운바탕 기울임 제목+영문 보조) 추가, 시안 4장(분홍/연두 + 린넨 색) → `carousels/samples/cover-variants/`. 레퍼런스 사진·문구는 안 씀
- **12-15** (프로필 세션) 레퍼런스 3개(wooyea.house·bami.zip_·naggyshome) 정리 → 프로필·하이라이트 제안 `profile/README.md`, 캐러셀 디자인 포인트는 캐러셀 세션에 전달
- **12-13** 캡션: 하단 고정 문구 다시 넣음 (사용자 요청)
- **12-13** 캡션: 최종 영상(subtitles_final.md) 기준 짧은 버전으로 줄임 (하단 고정 문구·#르그랑콘센트 뺌)

- **12-13** 시오튜 릴스 시작: 드라이브 사진 67·영상 8 받음, 16컷 38.4초 1차 편집(원색·원속도, 도착 컷은 Siotu 간판 보이게 왼쪽 크롭) + Paperlogy 자막 13줄 제안
- **12-13** DM 문구 정리(기본·짧은 버전·자주 올 질문 답장) → `reels/bangsan/dm.md`. 노션 페이지·DM의 "주문해주세요" → 자막과 같은 "주문해주십니다"로 통일
- **12-13** (공유자료 세션) 공유용 노션 페이지는 인스타 세션이 만든 페이지(4354d038…) 하나로 확정 → `notion_draft.md`에 그 페이지에 없는 항목 목록 정리. 페이지 문구 "주문해주세요"→"주문해주십니다" 수정 필요
- **12-13** (블로그 세션) 최종 자막(subtitles_final.md) 기준으로 네이버 블로그 글 완성. 가격은 체감 표현만 쓰고 수치는 ○○, '최저가' 안 씀, #삼원전기 태그 뺌, 전화번호는 게시 확인 표시
- **12-13** (공유자료 세션) 노션 세션을 이 세션에 통합(구성 세션 안내). 릴스 최종본 확정 받음 → `notion_draft.md` 문구를 최종 자막("주문해주십니다")에 맞춤. 아이디어 선택·전화번호 게재 여부 답 오기 전엔 노션 생성 보류
- **12-10** (구성 세션) 같은 주제 세션 통합: 기획→조율 세션, 릴스 커버→프로필 세션, 노션→공유자료 세션. 합쳐진 세션 3개 보관. 세션 지도는 `SKILLS.md`
- **12-10** 사용자 요청으로 릴스 커버 세션을 프로필 세션에 통합(커버 세션 보관). 커버 사용법: `node profile/src/cover.js l=1 photo=사진.jpg t="첫줄/둘째줄" out=커버.png` / `l=2 ep=02 s="부제1/부제2"` (조정 `pos="50% 30%"`, `y=`)
- **12-10** (캐러셀 세션) `carousels/` 생성: 작업 방식 README, HTML+Playwright 템플릿(표지·본문·CTA, Pretendard, 하이라이트 H1 뉴트럴 팔레트, 표지는 사진 꽉/페이퍼 둘 다), 샘플 3장(6/1 과세기준일 초안 1·3·8번 장) 렌더. social-media-skills 스킬(carousel-writer 등)은 이 세션 스킬 목록에도 없어 직접 작성
- **12-10** (공유자료 세션) `share/README.md` 작성: 공유자료 형태 비교(노션 공개 페이지 추천), 댓글 키워드→DM·댓글 답 템플릿, 자동 DM(빠른 답장/ManyChat, 비밀번호 안 받음), litt.ly 연결, 아이디어 3개 제안 → 선택 대기. social-media-skills 스킬은 이 세션에 없어 못 씀
- **12-10** (기획 총괄 세션) 콘텐츠 기둥 4개 초안(순서·구매처·리빙·세금) + 4주 캘린더 초안(주 3회) 작성 → `plan/`. social-media-skills 플러그인 스킬은 이 세션에서 "Unknown skill"로 안 불려서 직접 작성
- **12-10** (프로필 세션) 손그림 하이라이트 수채화·크레파스 버전 추가 (`draw_wc_*`, `draw_cr_*`)
- **12-09** (프로필 세션) 하이라이트 레퍼런스 jubilee_ssu(손그림 일러스트) 추가 → 색연필풍 손그림 시안 5개 `profile/highlight/draw_*.png`
- **12-09** (프로필 세션) 하이라이트 추가 시안 H1 멀티 뉴트럴 / H2 화이트 / H3 차콜 (아이콘만, 얇은 선) → `profile/highlight/h*_*.png`
- **12-09** (커버 세션) home.and.peace 스타일로 방향 변경 → 릴스 커버 템플릿 ①제목형(위 1/3 가운데)·②시리즈형(Ep.01+부제) 제작 (`profile/src/cover_tpl.html`, `cover.js`, 샘플 `preview/v4_*`)
- **12-09** (프로필 세션) 레퍼런스를 home.and.peace로 변경: 이름·소개글 새 안, 하이라이트를 집 사진 커버 3개로 제안, 레퍼런스 스크린샷 `profile/reference/` 저장 → 커버 세션에 새 방향 전달
- **12-09** 캡션: "주문해주십니다"(자막)가 정확하다고 사용자 확인 → 캡션 수정
- **12-08** (블로그 세션) 네이버 블로그 글 뼈대 작성: 제목 후보 3, 소제목 7, 사진·영상 위치(script_v2.json 기준), 태그 후보, 미확정 ○○ 11개 → `blog/bangsan-legrand.md`
- **12-08** (노션 세션) 블로그 대체용 노션 페이지 구성 초안 작성(`reels/bangsan/notion_draft.md`), Notion 커넥터 연결 확인. 미확정 값은 ○○
- **12-08** (릴스 커버 세션) 2차 시안 A~D 전달 → 사용자가 오늘의집 피드·본인 블로그형 커버를 레퍼런스로 줌 → 3차 E 매거진 피드 / F 블로그 왼쪽 / G 블로그 가운데 제작 (`profile/preview/v3_*`). 선택 대기
- **12-08** 캡션을 사용자 편집본(25.0초, subtitles_user.md) 기준으로 재작성: "대부분 다 있음·없는 건 주문" 정보 추가, 가격은 여전히 `○○원` 자리표시
- **12-08** 사용자 요청으로 릴스 커버 제작을 커버 전용 세션으로 분리
- **12-08** (프로필 세션) 하이라이트 확정: 베이지·아이콘만(포인트 점·영문 제거) → `profile/highlight/final_1~5.png`. 소개글은 이모티콘 빼고 줄 구분선(ʚɞ) 넣은 안 1/안 2 제안 (결합 문자 `݁`는 깨질 수 있어 제외)
- **12-08** 사용자 요청 반영: 자막 폰트 Paperlogy로, 원래 영상 소리 전부 제거(음성만), 큰 키워드·BBIBBI_AROUND 워터마크 제거. 끊김 원인 = 두 파트를 `-c copy`로 이은 이음매(10.2s) 타임스탬프 깨짐 → 30fps 재인코딩으로 다시 이음(749프레임 간격 균일 확인). 1~3프레임 '튐' 의심 구간은 확인해 보니 정상 컷 전환
- **12-08** 사용자 음성(CapCut TTS, 화면녹화 2개 — 이음매 겹침·누락 없음) 받아 `media/voice_user.wav`로 이어붙임. 14문장을 각 컷 시작에 맞춰 배치(script_user.json `voice.lines`), 원래 영상 소리는 35%로 깔고 자막을 음성 문구·타이밍으로 교체
- **12-08** 프로필 세팅 제안(이름·소개글·고정·하이라이트), 릴스 커버 시안 1차 4개·2차 4개, 하이라이트 커버 3종×5개 제작 → `profile/`로 옮기고 프로필 전용 세션으로 이관
- **12-07** 자막 수정: 주소 자막 삭제, "르그랑 제품 대부분 다 있고 / 없는 제품도 사장님께 보여드리면 / 주문해주신대요" 추가 (사용자 요청)
- **12-07** 사용자가 라이브 원본으로 직접 편집한 영상(2개로 나눠 전송) 받음 → 이어붙여 기준 영상으로 사용, 컷 타이밍에 맞춰 자막만 얹은 체크본 제작 (build_user.py)

- **12-07** 드라이브에서 IMG_0523(삼원전기 앞 라이브)·0524·0525(이전 안내문 근접)·0654(모퉁이 화살표 간판) 받음. 0523은 간판만 잘라 1번 컷, 0525·0654 추가, 미래상사(v0667) 제외 → 26.9초

- **12-07** 받은 라이브 5개 전부 원속도로 사용(v0667 미래상사 앞 지나가는 장면 추가), IMG_0663 다시 넣음 → 27.8초. 컷 목록(cuts.jpg/md) 자동 생성 + 없는 장면 3칸(삼원전기 매장, 가격 근거, IMG_0654)

- **12-07** 캡션 세션이 새 주제(삼원전기 비교)로 캡션 재작성: 최종안 1개 + 첫 줄 대안 3개, 가격은 `○○원` 자리표시 (근거 확보 전 게시 불가)

- **12-07** IMG_1600(사장님이 제품 꺼내는 사진)·IMG_1601(르그랑 선반) 추가 → 26.3초. 드라이브 업로드는 정지 사진만 올라가 라이브 못 받음 (채팅에 "비디오로 저장" 영상 첨부 요청)
- **12-07** 주제를 "삼원전기보다 저렴한 숨은 르그랑 판매처"로 변경. 자막 없는 영상본(25.3초, 사진 고정, 라이브 원속도) 제작, 새 주제 자막 제안 작성, 캡션 세션에 재작성 요청

- **12-07** 캡션 세션이 subtitles.md 기준으로 캡션 작성 ("최저가" 빼고 "르그랑 숨은 판매처 아세요?"로 시작)
- **12-07** 계정 릴스 스타일로 재편집, 색보정 제거(P3 변환 오류 수정), 라이브포토 원속도로 변경, 자막·스토리보드 자동 내보내기 추가, 캡션 하위 세션 생성, 이 인계 문서 작성
- 이전: 무음 버전·워킹투어 버전·나레이션 버전 제작, MeloTTS 설치, 폰트 세팅, 안전영역 템플릿, 6월 1일 캐러셀 초안, `index.html` 날짜 오류 수정



===== 파일: SKILLS.md =====

# 세션별 스킬 지도 (2026-12-10)

목표: 핸드폰만으로 릴스·캐러셀·팔로워 공유자료·캡션·블로그를 관리.
모든 세션은 저장소 `suuuuuuzanne/taxguide`, 브랜치 `claude/instagram-agent-skill-connect-k6k3al`을 같이 써요.

## 세션 → 쓸 스킬

| 세션 | 역할 | 스킬 |
|---|---|---|
| Instagram 영상제작 (`session_01WRngj3pdhC47c6D4B4vcs5`) | 릴스 편집·자막 | **ffmpeg-skill**(컷·자막·음량·내보내기 점검), **hyperframes**(모션그래픽·자막 애니메이션), **reverse-any-video**(레퍼런스 영상 → 편집 가능한 모션그래픽, MotionClone 대체), ghost-editor(시험용), social: reels-script, short-form-video-script, captions-and-clipping, instagram-reels-publishing |
| 조율·기획 총괄 "인스타 완성 후 블로그/노션 작성" (`session_01WRngj33nggdET5GhU55Eh8`) | 영상 확정 → 블로그·공유자료 넘기기 + 기획·캘린더·바이럴 분석 (12-10 기획 세션 합침) | **rea-video**(프레임 단위 역분석), **youtube-watch**(유튜브 보고 학습), social: content-pillars, content-calendar, batch-content-plan, viral-reverse-engineering, trend-jacking, analytics-and-reporting |
| 캐러셀 제작 (`session_01WRngj1PgT7TevXcwrjbFE3`) | 캐러셀 기획·이미지 | social: carousel-writer, hook-writer, design-and-templates, quote-cards-and-text-graphics, infographic-and-data-viz |
| 팔로워 공유자료·댓글 DM (`session_01WRngj2AdQwbpf2ZAJ8vzy4`) | 리드마그넷·DM 문구·공유용 노션 페이지 (12-10 노션 세션 합침) | social: lead-magnets-and-funnels, social-selling-and-dm, reply-and-comment-writer, link-in-bio-and-traffic |
| 인스타 캡션 작성 (`session_01WRngj25tQkkqLw6NqkgwMs`) | 캡션 | 저장소 reel-caption 스킬, social: caption-writer, hashtag-strategy, instagram-seo |
| 네이버 블로그 글 (`session_01WRngj2Vt3ernsywKFUBYXg`) | 블로그 글(업로드는 사용자) | social: cross-platform-repurposing, ai-search-optimization, humanizer |
| 인스타 프로필 세팅 (`session_01WRngj384uDFM5kYAvLKDXK`) | 소개글·하이라이트·릴스 커버 (12-10 커버 세션 합침) | social: profile-optimization, thumbnail-design |

보관(archive)한 세션: 기획(`session_01WRngj2BnMyJ6Y4NL3VFzwj`), 릴스 커버(`session_01WRngj3uAJbqutGystbxuEF`), 노션(`session_01WRngj4GcPFQdNNTMyoVMXo`) — 필요하면 되살릴 수 있음.

## 영상 스킬 출처와 주의점

| 릴스에서 본 이름 | 실제 저장소 | 클라우드(핸드폰 작업)에서 |
|---|---|---|
| Ghost-editor | kurbaitaev/ghost-editor | ⚠ 공식 지원은 애플실리콘 맥뿐. 리눅스 미검증, 설치 약 4GB(Whisper·OpenCV). 시험용 |
| ffmpeg-skill | kajisho5/ffmpeg-skill (포크 여러 개, 원본 불확실) | ✅ ffmpeg 6.1 + 파이썬만 필요 |
| MotionClone | blixvip/MotionClone | ❌ 윈도우 앱 + ChatGPT/Codex 로그인 필요 → 대신 hyperframes의 reverse-any-video |
| Claude-youtube | 같은 이름 저장소 없음 → imtylervo/youtube-watch | ⚠ 클라우드 IP는 유튜브가 다운로드를 막는 경우가 있음. 막히면 화면녹화 파일로 |
| Rea-video | JuneYaooo/rea-video | ✅ (VLM 키 없으면 Claude가 직접 프레임을 봄) |
| Hyperframes | heygen-com/hyperframes | ✅ Node + 크롬. 사용 기록(usage note)을 HeyGen에 보냄 — 거절 가능 |
| Awesome claude video skills | zhuyansen/awesome-claude-video-skills | 스킬이 아니라 목록. 필요한 걸 찾을 때 참고 |

설치: 환경 "기본값"의 설정 스크립트가 새 컨테이너마다 `~/.claude/skills`에 설치(12-10 승인·저장됨, 새 컨테이너부터 적용. 이미 떠 있는 컨테이너엔 없음). 확인: `ls ~/.claude/skills`.



===== 파일: PC_SETUP.md =====

# 내 PC(맥/윈도우)에서 이어서 작업하기

클라우드 세션은 영상·폰트 같은 큰 파일(git 제외)이 컨테이너가 바뀌면 사라져요. PC에서 하면 파일이 그대로 남아요.

## 1. 한 번만 설치
| | 맥 (터미널) | 윈도우 (PowerShell) |
|---|---|---|
| 패키지 관리자 | https://brew.sh 설치 | `winget` (기본 포함) |
| git·ffmpeg·node·python | `brew install git ffmpeg node python` | `winget install Git.Git Gyan.FFmpeg OpenJS.NodeJS Python.Python.3.12` |
| 파이썬 라이브러리 | `pip3 install pillow numpy` | `pip install pillow numpy` |
| 브라우저(자막 렌더용) | `npm i -g playwright && npx playwright install chromium` | 같음 |
| Claude Code | `npm i -g @anthropic-ai/claude-code` | 같음 |

## 2. 저장소 받기
```
git clone https://github.com/suuuuuuzanne/taxguide.git
cd taxguide
git checkout claude/instagram-agent-skill-connect-k6k3al
```
(playwright를 전역이 아니라 저장소에서 쓰려면 `npm i playwright` 한 번)

## 3. git에 없는 파일 넣기 (폴더 이름 정확히)
| 넣을 곳 | 파일 |
|---|---|
| `reels/fonts/` | `Ajaseu-Bold.ttf` (드라이브 '아자스체B.ttf' 이름 바꿔서), 필요하면 `Paperlogy-7Bold.woff2` 등 |
| `reels/siotu/media/` | `live_part1.mov`·`live_part2.mov`·`live_part3.mov` (라이브 합본 3개, 순서대로), `v0747.mov`, `v0749.mov`, `v0773.mov` (아이폰 원본 IMG_0747/0749/0773), `voice_raw.wav`(아래) |
| `reels/bangsan/media/` | 방산 작업 다시 할 때만 (HANDOFF 4번) |

- `voice_raw.wav`: CapCut 화면녹화 2개를 이어 붙인 것 →
  `ffmpeg -i 녹화1.mov -i 녹화2.mov -filter_complex "[0:a][1:a]concat=n=2:v=0:a=1,aresample=48000[a]" -map "[a]" reels/siotu/media/voice_raw.wav`
- `live_all.mov`: `ffmpeg -i live_part1.mov -i live_part2.mov -i live_part3.mov -filter_complex "[0:v]fps=30,setpts=PTS-STARTPTS[a];[1:v]fps=30,setpts=PTS-STARTPTS[b];[2:v]fps=30,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0,format=yuvj420p[v]" -map "[v]" -c:v libx264 -crf 10 -color_range pc -colorspace bt709 reels/siotu/media/live_all.mov` (reels/siotu/media 안에서)

## 4. 실행
```
cd reels/siotu
python3 -I build.py            # 처음: 컷·렉 제거·음성·자막 전부 (10~15분)
REUSE=1 python3 -I build.py    # 자막·음성만 바꿀 때 (1분)   윈도우: set REUSE=1 && python build.py
```
결과: `reels/siotu/build/siotu_voice.mp4`

## 5. Claude랑 PC에서 이어가기
- 저장소 폴더에서 `claude` 실행 → "HANDOFF.md 읽고 시오튜 이어서" 라고 하면 됨 (CLAUDE.md가 HANDOFF를 먼저 읽게 함)
- 폰·웹에서도 그 PC 세션을 쓰려면 저장소 폴더에서 `claude remote-control` (또는 Claude 데스크톱 앱 설정 → Claude Code → Remote Control에 이 폴더 추가)



===== 파일: .claude/skills/reel-caption/SKILL.md =====

---
name: reel-caption
description: Write the Instagram caption for a bbibbi_around reel from the reel's finished on-screen subtitles. Use when asked to write or revise a reel caption (인스타 캡션) for a project under reels/.
---

# 릴스 캡션 작성 (bbibbi_around)

캡션은 **영상이 먼저** 나온 뒤에 써요. 영상 쪽 세션이 자막을 영상 길이에 맞춰 확정하면,
그 자막을 근거로 캡션을 만들어요. 영상에 없는 내용을 지어내지 않아요.

## 읽을 파일 (reels/<프로젝트>/)

| 파일 | 내용 |
|---|---|
| `subtitles.md` | 자막 타임라인 (시간 · 큰 키워드 · 자막). **캡션의 1차 근거** |
| `subtitles.srt` | 같은 내용, 자막 파일 형식 |
| `storyboard.jpg` | 자막 한 줄마다 한 컷, 번호가 subtitles.md 행 번호와 같음 |
| `script_v2.json` | 장면 구성 (어떤 사진·영상이 어디에 쓰였는지) |
| `caption.md` | 이전 캡션 초안과 계정 공식. 있으면 이어서 고쳐요 |

영상 자체(mp4)와 원본 사진은 git에 없어요. 위 파일만으로 작업해요.

## 캡션에 반드시 들어갈 4가지

1. **어그로 (첫 줄)**: 피드에서 "더 보기" 전에 보이는 1~2줄이에요. 영상 첫 장면의 키워드·자막과 이어지게 써요.
   - 질문형, 손해 강조형, 비밀 공개형 중 3개를 먼저 써 보고, 제일 센 것 하나를 고르세요.
   - 과장은 되지만 **거짓은 안 돼요**. 확인 안 된 "최저가", "무조건", "반값" 같은 단정은 쓰지 않아요.
2. **주제**: 무엇에 대한 영상인지 한 줄 (예: 르그랑 스위치·콘센트 사는 곳).
3. **정보성**: 저장할 이유를 줘요.
   - 📍 가게 이름 / 주소 / 찾아가는 팁 (자막에 나온 것만)
   - 실제로 도움이 되는 팁 1~2개 (예: 인터넷가와 비교해서 사기)
4. **목적 (CTA)**: 이 영상으로 얻고 싶은 행동을 하나 정해서 마지막에 분명하게 넣어요.
   - 저장 📌 / 댓글 키워드("르그랑" 남기면 DM) / 팔로우 중 주목적 1개, 보조 1개까지만.

## 계정 공식 (기존 캡션에서 가져온 형식)

```
<어그로 첫 줄>🙋🏻‍♀️
<주제 한 줄>🙄

📍 <가게> / <주소>
<찾아가는 팁>!
<보조 설명> →

<핵심 정보>💡

<댓글 CTA>💛

궁금한 점 있으면 댓글 남겨주세요 💬
저장해두고 <상황> 때 꺼내보세요 📌

______________________________________

➿ 반셀프로 2천만원 아낀 썰 풀어드립니다😎
📮@bbibbi_around 팔로우하고 정보 챙겨가세요.
```

- 해요체, 줄마다 짧게, 문단 사이 빈 줄.
- 이모지는 줄 끝에 하나씩만.
- 해시태그는 3~5개, 맨 끝에. 지역 + 품목 + 상황 (예: #방산시장 #르그랑스위치 #셀프인테리어).

## 작업 순서

1. `subtitles.md`와 `storyboard.jpg`를 읽고, 영상의 흐름(훅 → 이동 → 도착 → 정보 → 마무리)을 한 줄씩 요약해요.
2. 어그로 후보 3개 → 1개 선택 (선택 이유 한 줄).
3. 공식대로 캡션 작성.
4. 아래 점검표를 하나씩 확인하고, 걸리는 게 있으면 고쳐요.
5. `caption.md`에 저장: 최종 캡션, 어그로 후보 3개, 점검표 결과, 확인이 필요한 사실.

## 점검표

- [ ] 첫 줄이 영상 첫 장면(키워드·자막)과 같은 이야기인가
- [ ] 주제·목적·정보성·어그로 4가지가 다 있는가
- [ ] 주소·가게 이름·전화번호가 자막/기존 캡션과 글자 하나까지 같은가
- [ ] 영상에 없는 사실(가격, 할인율, 영업시간)을 지어내지 않았는가. 필요하면 "확인 필요"로 따로 적기
- [ ] 근거 없는 "최저가" 단정이 없는가 (가격 비교 근거가 있을 때만)
- [ ] 협찬·할인을 받았다면 첫 줄에 #광고 / 협찬 표기
- [ ] CTA가 주목적 1개 + 보조 1개 이하인가
- [ ] 해시태그 3~5개

## 끝나면

`HANDOFF.md`의 "다음 할 일"과 "진행 기록"에 캡션 작업 결과를 한 줄씩 적고 같이 커밋하세요.



===== 파일: blog/bangsan-legrand.md =====

# 네이버 블로그 — 방산시장 르그랑 숨은 판매처 (에스피전기)

> **상태: 완성본 (12-13)**. 업로드는 사용자가 직접 해요. 아래 "본문" 코드블록만 네이버 에디터에 붙여넣으면 돼요.
> 도입부는 최종 캡션(78336e0) 첫 두 줄 "방산시장 스위치, 다들 삼원전기만 가시죠? / 골목 안 숨은 르그랑 판매처 알려드릴게요"에 맞췄어요.
> 근거: 최종 영상 `reels/bangsan/final/bangsan_final.mp4`(25.5초), `reels/bangsan/subtitles_final.md`(확정 자막 14줄), `reels/bangsan/caption.md`
> 게시 전에 맨 아래 "남은 빈칸"의 ○○를 채우거나 그 줄을 지워 주세요.

---

## 제목 (하나 고르기)

| | 제목 | 비고 |
|---|---|---|
| 1 | 방산시장 르그랑 스위치·콘센트 사는 곳, 골목 안 숨은 판매처 에스피전기 | **추천.** 검색어(방산시장·르그랑·스위치·콘센트)가 앞에 다 들어가고 가격 단정이 없어요 |
| 2 | 방산시장 스위치 숨은 판매처, 에스피전기 찾아가는 법 (르그랑) | 영상 제목 "방산시장 / 스위치 숨은 판매처"와 같은 표현 |
| 3 | 방산시장 르그랑, 삼원전기 말고 에스피전기도 있어요 | 상호 비교형. 상호 표기(삼원전기/삼원상사) 확인 후 사용 |

- 가격 수치 비교는 넣지 않았어요(근거 없음, 캡션에서도 뺌). "최저가", "더 싸다" 같은 단정은 근거(같은 제품 두 가게 가격)가 없어서 제목에 안 써요.

---

## 본문 (붙여넣기용)

- `[사진: …]` / `[영상: …]` 줄은 그 자리에 사진·영상을 넣고 줄은 지우세요.
- `(소제목)`은 에디터의 소제목, `(인용구)`는 인용구 블록, `(구분선)`은 구분선으로 넣으면 돼요.
- `○○`는 확인되면 채우고, 모르면 그 줄을 지우세요.

```
[대표 사진: IMG_0662 — 르그랑 진열장]

안녕하세요, 반셀프로 구축 아파트 고치고 있는 삐삐커플이에요🙋🏻‍♀️

방산시장 스위치, 다들 삼원전기만 가시죠?

저도 그랬는데요,
골목 안쪽에 르그랑 파는 곳이 하나 더 있더라고요.
오늘은 골목 안 숨은 르그랑 판매처,
에스피전기 찾아가는 법 알려드릴게요!
(내돈내산, 협찬 아님)

[영상: bangsan_final.mp4 (25초) 또는 인스타 릴스 링크 ○○]


(소제목) 📍 에스피전기 위치·정보

(인용구)
에스피전기
서울 중구 을지로33길 36 (방산시장)
☎ 02-2265-3933   ← 게시 확인 전. 안 넣을 거면 이 줄 삭제
영업시간 ○○ / 휴무 ○○

[지도: 네이버 지도에서 '에스피전기' 또는 주소로 장소 첨부]


(소제목) 🚶 찾아가는 법

① 예전 자리엔 이전 안내문만 있어요

[사진: IMG_0656 — 예전 자리 이전 안내문]
[사진: IMG_0525 — 이전 안내문 가까이]

예전 자리로 가시면 가게는 없고 이전 안내문만 붙어 있어요.
당황하지 마시고 안내대로 골목 안쪽으로 들어가시면 돼요!

② 화살표 따라 골목 안쪽으로 쭉

[사진: IMG_0654 — 모퉁이 화살표 간판]
[사진: IMG_0658 — 골목 안쪽]

모퉁이에 있는 화살표를 따라
골목 안쪽으로 쭉 들어가세요.

③ 간판 사이 빨간 글씨를 찾으세요

[사진: IMG_0657 — 간판 사이 빨간 글씨]

간판이 빼곡해서 그냥 지나치기 쉬워요.
간판 사이 빨간 글씨가 보이면 거의 다 왔어요!

④ 문에 빨간 글씨 보이면 도착!

[영상: v0659 — 가게 도착 라이브포토 (선택)]
[사진: IMG_0661 — 가게 문]
[사진: IMG_0660 — 가게 외관]

문에 빨간 글씨로 '에스피전기'가 보이면 성공이에요🙌


(소제목) 🔌 매장 안 — 르그랑 제품 대부분 다 있어요

[사진: IMG_0666 — 매장 안 진열]
[사진: IMG_0663 — 르그랑 스위치·콘센트 진열]
[사진: IMG_1601 — 르그랑 선반]

르그랑 제품은 대부분 다 있어요💡
매장에 없는 제품도 사장님께 보여드리면 주문해주십니다!

찾는 제품 사진이나 품번을 미리 캡처해 가시면
사장님께 보여드리기 편해요.

[사진: IMG_1600 — 사장님이 제품 꺼내 주시는 모습]


(소제목) 💰 가격은 어땠냐면요

제가 샀을 때는 르그랑 기준으로
삼원전기보다 저렴하게 느껴졌어요.

다만 가격은 시기·수량·제품마다 달라질 수 있어서
가시기 전에 두 곳 다 물어보고 비교해 보시는 걸 추천드려요!


(구분선)

(소제목) ✔️ 한 번에 정리

· 위치: 방산시장, 서울 중구 을지로33길 36 (예전 자리 아님!)
· 찾는 법: 이전 안내문 → 화살표 따라 골목 안쪽 → 간판 사이 빨간 글씨
· 르그랑 제품 대부분 있음, 없는 제품은 주문 가능
· 가격: 제 경험으론 저렴했지만, 가기 전 비교 추천
· 이런 분께: 르그랑 스위치·콘센트 바꾸시는 분, 방산시장에서 비교해 보고 사고 싶은 분


방산시장 가실 때 저장해 두고 꺼내보세요📌
궁금한 점은 댓글로 남겨주시면 아는 만큼 답해드릴게요💬

반셀프로 ○천만원 아낀 이야기, 인스타에서도 풀고 있어요😎
👉 인스타그램 @bbibbi_around

이웃추가 해두시면 셀프인테리어 정보 계속 챙겨가실 수 있어요🙌
```

---

## 태그 (본문 아래 태그 칸에 붙여넣기)

```
#방산시장 #방산시장르그랑 #르그랑 #르그랑스위치 #르그랑콘센트 #에스피전기 #을지로 #스위치교체 #콘센트교체 #셀프인테리어 #반셀프인테리어 #구축아파트인테리어 #인테리어자재
```

- `#삼원전기`는 뺐어요. 다른 가게 실명 태그인데 가격 근거가 없고, 상호 표기도 아직 확인 전이에요.

---

## 남은 빈칸 (게시 전 확인)

- 확정: 협찬 아님 → 도입부에 "내돈내산, 협찬 아님" 표기 (12-13 사용자 확인)


| # | 항목 | 본문 위치 | 없으면 |
|---|---|---|---|
| 1 | 상호 '삼원전기' vs '삼원상사' | 도입, 💰 섹션, 제목 3 | 확인될 때까지 본문은 영상 자막대로 '삼원전기' |
| 2 | 전화번호 02-2265-3933 게시 여부 | 📍 인용구 | 안 넣으면 ☎ 줄 삭제 |
| 3 | 영업시간·휴무일 | 📍 인용구 | 그 줄 삭제 |
| 4 | 인스타 릴스 링크 | 도입부 영상 자리 | 영상 파일을 직접 올리면 됨 |
| 5 | "○천만원 아낀" 금액 | 마무리 | 줄 삭제. ⚠️ 인스타 캡션에는 "2천만원"이라고 이미 적혀 있어요. 맞는 금액이면 블로그도 2천만원으로 맞추세요 |
| 6 | 사진 번호와 장면이 맞는지 | 본문 전체 | `script_v2.json`의 장면 배치를 보고 추정. 특히 IMG_0658·0660·0661 확인 |



===== 파일: carousels/README.md =====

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



===== 파일: drafts/instagram-0601-carousel.md =====

# 인스타 캐러셀 초안 — "6월 1일 과세기준일"

- 원본: `index.html` (bbibbi_around 부동산 세금 가이드)
- 형식: 인스타그램 캐러셀, 8장, 4:5 세로 (1080×1350)
- 목표: **저장** (집 계약 앞둔 사람이 나중에 다시 꺼내 보게)
- 톤: 원본과 같은 해요체, 이모지는 ✅ ❌ 📌 ⚠️ 정도만

> 금액 표(매매가별 예상 보유세)는 일부러 뺐어요. 아래 "원본 검토 메모" 참고.

---

## 슬라이드

### 1. 커버
- **큰 글씨:** 6월 1일에 잔금 치르면
  올해 보유세, 전부 내가 냅니다
- **작은 글씨:** 집 계약 전에 꼭 저장 →

### 2. 규칙
- **헤드라인:** 매년 6월 1일 = 과세기준일
- **보조:** 이날 집주인이 재산세·종부세 1년치를 전부 냅니다

### 3. 기준은 '계약일'이 아니에요
- **헤드라인:** 잔금일 vs 등기 접수일
  → 둘 중 **빠른 날**이 기준
- **보조:** 잔금을 6/1에 치르면, 등기가 6/2여도 6/1 소유자예요

### 4. 비교
- ❌ **6/1 이전 또는 6/1 당일** 잔금·등기 → 올해 세금 **매수자** 부담
- ✅ **6/2 이후** 잔금·등기 → 올해 세금 **매도자** 부담
- **보조:** 딱 하루 차이

### 5. 매도자 vs 매수자
- **매도자:** 6/1까지 넘기고 싶어요
- **매수자:** 6/2 이후에 받고 싶어요
- **보조:** 같은 날짜, 정반대 이해관계 → 협상 포인트

### 6. 매수자 체크리스트 ①
- ✅ 계약서 특약에 "잔금일 6월 2일 이후" 명시
- ✅ 등기 접수일도 6/2 이후로 법무사와 미리 조율

### 7. 매수자 체크리스트 ②
- ✅ realtyprice.kr에서 공시가격 조회 → 세금 규모 확인
- ✅ 매도자가 6/1 전 잔금 원하면 → 가격 협상 카드로
- ✅ 이미 6/1 전 등기했다면 → 7·9월 재산세, 12월 종부세 자금 준비

### 8. 마무리 + CTA
- **헤드라인:** 날짜 하나로 수십~수백만 원
- **CTA:** 📌 집 보러 다닐 때 다시 보게 **저장**해 두세요
- **작은 글씨:** 2026년 기준 · 정보 제공 목적이며 세무 조언이 아닙니다 · 중요한 결정 전 세무사 상담 권장

---

## 디자인 방향
- 원본 페이지 톤 유지: 날짜 "6 / 1"을 크게 반복하는 시각 장치
- 슬라이드마다 텍스트는 헤드라인 1줄 + 보조 1~2줄 이내
- ❌는 빨강 계열, ✅는 초록 계열로 4번 슬라이드 대비 강조
- 모든 슬라이드 하단 오른쪽에 `bbibbi_around` 작게, 페이지 번호(1/8…)

---

## 캡션 (3가지 중 고르기)

### A. 손실 강조 (추천)
```
6월 1일에 잔금 치르면, 올해 보유세는 전부 내 몫이에요.

재산세·종부세는 매년 6월 1일 기준 소유자에게
1년치가 통째로 나가요.
기준은 계약일이 아니라 잔금일·등기 접수일 중 빠른 날.

매수자라면 '6월 2일 이후 잔금'을 특약에 넣는 것만으로
올해 보유세를 안 낼 수 있어요.

📌 집 계약 앞두고 있다면 저장해 두세요.

※ 2026년 기준, 정보 제공 목적이며 세무 조언이 아닙니다.

#부동산세금 #재산세 #종부세 #내집마련 #부동산계약
```
추천 이유: 첫 줄만 보고도 "나 해당되나?" 싶어서 펼쳐 보게 되고, 목표인 저장으로 바로 이어져요.

### B. 질문형
```
6월 1일 전 등기, 알고 하셨어요?

하루 차이로 올해 재산세·종부세를 누가 내는지가 바뀌어요.
6/1 당일까지 넘어오면 매수자, 6/2부터면 매도자.

중개사가 먼저 말 안 해주는 경우가 많아요.
슬라이드 넘겨서 체크리스트까지 확인해 보세요 →

#부동산세금 #재산세 #종부세 #내집마련 #부동산계약
```

### C. 협상 팁형
```
매도자와 매수자가 정반대로 원하는 날짜가 있어요. 6월 1일.

매도자는 6/1까지 넘기고 싶고,
매수자는 6/2 이후에 받고 싶어요.
이 하루가 그대로 협상 카드가 돼요.

📌 계약 전에 저장해 두세요.

#부동산세금 #재산세 #종부세 #내집마련 #부동산계약
```

해시태그는 인스타 최근 정책에 맞춰 5개로 제한했어요.

---

## 원본 검토 메모 (`index.html`)

1. ✅ **수정 완료 — 틀린 부분 — 매수자 설명:** "6/1 이후 등기 → 올해 세금 0원"이라고 돼 있는데,
   6월 1일 당일 등기도 매수자가 내요. **"6/2 이후"**가 맞아요.
   같은 페이지의 다른 곳(❌ 5/31 or 6/1, ✅ 6/2 이후)과도 서로 안 맞아요.
2. ✅ **수정 완료 — 애매한 부분 — 매도자 설명:** "6/1 전에 넘겨야 한다"고 돼 있는데,
   6/1 당일에 넘겨도 매도자는 안 내요. "6/1까지(당일 포함)"가 더 정확해요.
3. **금액 표는 재확인 필요:** 1세대 1주택 특례(공정시장가액비율 43~45%, 특례세율)를
   넣어 제가 대략 계산해 보면 재산세가 표보다 낮게 나와요.
   예: 공시가 3.5억이면 약 35~40만 원 수준(표는 50~70만 원).
   다만 제 계산도 개략치라 확정은 못 해요. 게시 전에 위택스 세액 계산기나
   세무사 확인을 권해요. 그래서 캐러셀에서는 금액 표를 뺐어요.
4. **종부세 17억 행:** 공시가 약 12억이면 1세대 1주택 공제(12억)와 거의 같아서
   종부세는 0원에 가까워요. "+수십만원~"은 과하게 보일 수 있어요.
5. 공시가 비율이 표 머리에는 "시세 약 70%", 아래 설명에는 "약 60~75%"라서 서로 달라요.



===== 파일: plan/calendar.md =====

# 4주 게시 캘린더 — ⚠️ 초안, 확정 아님

> 작성: 2026-12-10, 기획 총괄 세션. 기둥은 `plan/pillars.md`(이것도 초안).
> 원칙: **주 3회** (릴스 2 + 캐러셀 또는 공유자료 1), 블로그는 릴스에서 파생해 주 1회 이하.
> 사용자는 핸드폰으로만 작업 → 새로 찍어야 하는 건 주당 1개 이하로 잡았어요. 요일은 예시, 시간은 인사이트(팔로워 활동 시간) 받으면 정하기.
> 표의 "담당"은 `SKILLS.md` 세션 표 기준 (영상 편집 · 캐러셀 · 공유자료·DM · 캡션 · 블로그 · 커버).

## 한눈에

| 주 | 월 | 수/목 | 토 | 블로그 |
|---|---|---|---|---|
| W1 (12/14–12/20) | 🎬 방산시장 르그랑 릴스 *(확정되면)* | 📄 셀인 순서 체크리스트 캐러셀 | 🎬 공정 기록 릴스 1 | 방산시장 르그랑 (릴스 게시 후) |
| W2 (12/21–12/27) | 🎬 공정 기록 릴스 2 | 🧾 공유자료: 을지로 구매처 모음 v1 | 🎬 우리집 공간 릴스 (연말 분위기) | — |
| W3 (12/28–1/3) | 📄 올해 셀인 결산 캐러셀 (후회/잘한 것) | 🎬 공정 기록 릴스 3 | *(쉬는 날 가능)* | 공정 순서 정리글 |
| W4 (1/4–1/10) | 🎬 구매처 릴스 2호 | 📄 집 계약 전 저장: 과세기준일 캐러셀 *(금액 표 확인 후)* | 🎬 리빙템 릴스 | — |

🎬 릴스 · 📄 캐러셀 · 🧾 공유자료(노션/litt.ly)

## 주별 상세

### W1 (12/14–12/20)
| 게시물 | 기둥 | 소재 | 상태 / 막힌 것 | 담당 세션 |
|---|---|---|---|---|
| 방산시장 르그랑 릴스 | 2 구매처 | `reels/bangsan/build/bangsan_user_sub.mp4` | 영상 사용자 확인 대기, 캡션 `○○원` 가격 근거 없음 → **근거 없으면 비교 줄 빼고 게시** (캡션 대안 A/C) | 영상 편집 / 캡션 |
| 셀인 순서 체크리스트 캐러셀 | 1 순서 | 기존 공정 순서 릴스 내용 재활용 (새 촬영 없음) | 공정 순서 원문 필요 | 캐러셀 |
| 공정 기록 릴스 1 | 1 순서 | 갖고 있는 공정 사진·영상 | 어떤 공정 소재가 있는지 사용자 확인 | 영상 편집 |
| 블로그: 방산시장 르그랑 | 2 구매처 | `blog/bangsan-legrand.md` | 최종 자막·캡션 대기 | 블로그 |

### W2 (12/21–12/27)
| 게시물 | 기둥 | 소재 | 상태 / 막힌 것 | 담당 |
|---|---|---|---|---|
| 공정 기록 릴스 2 | 1 | 보유 소재 | — | 영상 편집 |
| 을지로 구매처 모음 v1 (공유자료) | 2 | 지금은 에스피전기 1곳 → 2~3곳 모이면 의미 있음 | **가게가 1곳뿐이면 W4 이후로 미루기** | 공유자료·DM |
| 우리집 공간 릴스 (연말) | 3 리빙 | 새로 찍기 (밝은 낮 실내, 30초 이하) | 커버 세션도 같은 집 사진 필요 → 한 번에 찍기 | 영상 편집 / 커버 |

### W3 (12/28–1/3)
| 게시물 | 기둥 | 소재 | 상태 / 막힌 것 | 담당 |
|---|---|---|---|---|
| 올해 셀인 결산 캐러셀 | 1 | 텍스트 위주 + 보유 사진 | 후회/잘한 것 3~5개 사용자에게 받기 | 캐러셀 |
| 공정 기록 릴스 3 | 1 | 보유 소재 | — | 영상 편집 |
| 블로그: 공정 순서 정리 | 1 | 릴스·캐러셀 재활용 | — | 블로그 |
- 연말연시라 주 2회로 줄여도 괜찮아요.

### W4 (1/4–1/10)
| 게시물 | 기둥 | 소재 | 상태 / 막힌 것 | 담당 |
|---|---|---|---|---|
| 구매처 릴스 2호 | 2 | 새로 찍기 (을지로 다른 가게) | 다음 가게 정하기 | 영상 편집 |
| 과세기준일 캐러셀 | 4 세금 | `drafts/instagram-0601-carousel.md` | **금액 표 위택스·세무사 확인 전엔 게시 안 함.** 표 없이 가도 됨 | 캐러셀 |
| 리빙템 릴스 | 3 | 새로 찍기 | 첫 리빙템 고르기 | 영상 편집 |

## 기둥 배분 (4주, 릴스·캐러셀·공유자료 11개 기준)
- 1 순서: 5개 (45%) · 2 구매처: 3개 (27%) · 3 리빙: 2개 (18%) · 4 세금: 1개 (9%)
- 세금이 목표 15%보다 적은 건 확인 안 된 금액 표 때문이에요. 확인되면 W4에 하나 더.

## 이 캘린더가 막혀 있는 곳 (사용자 답 필요)
1. 갖고 있는 공정 사진·영상이 어느 공정까지인지 → 공정 기록 릴스 1~3이 가능한지
2. 방산 릴스 가격 근거 — 없으면 비교 없이 게시해도 되는지
3. 게시 요일·시간 (인사이트 "팔로워 활동 시간" 캡처 주면 맞출게요)



===== 파일: plan/pillars.md =====

# 콘텐츠 기둥 (bbibbi_around) — ⚠️ 초안, 확정 아님

> 작성: 2026-12-10, 기획 총괄 세션. 사용자 확인 전이에요. 비율·이름 다 바뀔 수 있어요.
> 근거: 지금까지 만든 것(방산시장 르그랑 릴스, 6월 1일 과세기준일 캐러셀·세금 가이드 `index.html`, 도배 편 릴스, 프로필 방향 `profile/README.md`)
> 성과 숫자는 아직 거의 없어요. 확인된 건 "공정 순서" 릴스 16.5만(프로필 README의 고정 후보 메모) 하나뿐 → 실제 인사이트(도달·저장·공유·팔로우 전환) 받으면 비율 다시 잡기.

## 계정 한 줄 정의 (프로필 소개글 방향과 맞춤)

**30대 커플이 구축 아파트를 반셀프로 고치면서 알게 된 것 — 순서, 구매처, 돈.**
목표 행동: **저장** (나중에 셀인할 때 다시 꺼내 보게) > 공유 > 팔로우

## 기둥 4개 (초안)

| # | 기둥 | 비율(안) | 왜 | 지금 있는 것 | 주 형식 |
|---|---|---|---|---|---|
| 1 | **반셀프 셀인 순서·공정 기록** | 40% | 계정 정체성의 중심. 이미 가장 잘 된 콘텐츠(공정 순서 16.5만)가 여기 | 공정 순서 릴스, 도배 편 릴스 | 릴스(과정·전후), 캐러셀(체크리스트) |
| 2 | **을지로·방산시장 자재 구매처** | 25% | 다른 계정이 잘 안 하는 "어디서 사나" 정보 → 저장·공유 잘 되는 유형. 블로그 검색 유입과도 연결 | 방산시장 르그랑(에스피전기) 릴스·블로그·노션 | 릴스(찾아가는 길), 블로그, 공유자료(구매처 모음) |
| 3 | **우리집 리빙템·완성 공간** | 20% → 점점 올리기 | 프로필 목표가 "리빙 크리에이터". 셀인 끝나면 이 기둥이 계정을 이어감. 협찬 연결도 여기 | 아직 없음 (하이라이트·커버용 집 사진 대기 중) | 릴스(공간 투어), 캐러셀(제품 정보) |
| 4 | **집 살 때 돈·세금** | 15% | 셀인 앞둔 사람 = 집 산 사람. 과세기준일·취득세 같은 정보는 저장률 높은 유형 | 6월 1일 과세기준일 캐러셀 초안, 세금 가이드 페이지 | 캐러셀, 공유자료 |

### 기둥별 주의
- **2 구매처:** 가격 비교·"최저가"는 근거(영수증·견적·가격표 사진) 있을 때만. 실명 비교(삼원전기 등)는 특히. 협찬이면 #광고.
- **4 세금:** 숫자·제도는 매번 국세청·위택스 등 공식 자료로 확인 후 게시. 틀리면 계정 신뢰가 깨지는 기둥이라 비율을 낮게 잡았어요. (6월 1일 캐러셀 금액 표도 아직 확인 전)
- **3 리빙템:** 사용자 말대로 "셀인 3~4개 : 리빙템 1개"로 섞다가 비율 올리기 (profile/README.md).

## 기둥에서 나올 시리즈 아이디어 (초안, 고르기용)

| 기둥 | 시리즈 | 예시 |
|---|---|---|
| 1 | `반셀프 Ep.○` (커버 ②시리즈형 템플릿과 맞음) | 철거→설비→전기→목공→도배→바닥 순서별 1편씩, "이 순서 틀리면 돈 두 번 나가요" |
| 1 | 셀인 하면서 후회한 것 / 잘한 것 | 1편 3~5개 |
| 2 | `을지로 구매처 지도` | 방산시장 르그랑 → 조명 → 타일·수전 등, 가게 1곳 = 릴스 1편 + 블로그 1편 |
| 3 | 우리집 ○○ 정보 | 공간 1곳 + 제품 정보 캐러셀 (댓글 "정보" → DM은 자동화 없으면 부담, 확인 필요) |
| 4 | 집 계약 전에 저장 | 과세기준일 / 취득세 / 잔금일 정하는 법 |

## 사용자에게 확인할 것
1. 기둥 4개·비율이 맞는지 (특히 세금 기둥을 계속 할지, 집·인테리어 계정에 섞여도 되는지)
2. 셀인이 지금 어느 단계인지 (찍을 수 있는 공정이 남았는지, 이미 끝났는지) → 기둥 1을 "실시간 기록"으로 갈지 "회고"로 갈지 정해져요
3. 인사이트 화면 캡처 (최근 릴스별 조회·저장·공유·팔로우) → 비율 근거



===== 파일: profile/README.md =====

# 프로필 세팅 (bbibbi_around)

목표: 셀인 팁 → 인테리어 → 리빙템까지 소개하는 **리빙 크리에이터**.
참고 계정(사용자가 보여줌): chaezip.home(감성 사진·피드 통일·하이라이트 정리), pmirum_2(시리즈 번호 붙이기 "Ep.○", 협찬 표기).

## 새 레퍼런스: home.and.peace (12-09, 사용자가 "이런 느낌으로")

스크린샷: `reference/home.and.peace_1.png`, `_2.png`

| 요소 | home.and.peace | 우리 적용 |
|---|---|---|
| 이름 칸 | `홈앤피스 \| Home•Lifestyle` (한글 이름 + 영문 분야, `•`) | `삐삐커플 \| 셀프인테리어•리빙` (검색 키워드 때문에 분야는 한글) |
| 소개글 | 3줄, 짧게. 1줄 끝 `⋆｡˚` + 이모지, 2줄 자격(오늘의집 FTC), 3줄 `제품 정보 ⤵` | 3줄, 구분선 없이 1줄 끝에 `⋆｡˚` |
| 링크 | inpock 링크 1개 | litt.ly 1개 |
| 하이라이트 | **집 사진**을 커버로, 2개만, 이름 앞 작은 태그 이모지 | 아이콘 대신 집 사진, 3개로 줄이기 제안 (사진 받기 필요) |
| 릴스 커버 | 밝은 뉴트럴 톤 실사 꽉 채움. 박스·카드·형광 없음. 흰 굵은 고딕, 작게, 위 1/3 가운데 2~3줄 / 또는 `Ep.01` + 부제 2줄 좌하단. 고정 3개 | 템플릿 ①·② 완료 (`src/cover_tpl.html`, `src/cover.js`, 샘플 `preview/v4_*`) |

## 레퍼런스 추가 (12-15): wooyea.house · bami.zip_ · naggyshome

스크린샷: `reference/wooyea.house.png`, `bami.zip_.png`, `naggyshome.png`

| 요소 | 관찰 | 우리 적용 제안 |
|---|---|---|
| 이름 칸 | bami: `밤이집 \| 밤티 신혼집 탈출기 • 리빙 • 신혼일상` — 닉네임+한 줄 컨셉+키워드 | `삐삐집 \| 구축 반셀프 인테리어 • 리빙` 안 추가 |
| 소개글 | bami: `•` 글머리 2줄 + 📧 이메일 + 📦 "밤이템 모음.zip ⇩" (링크 이름을 브랜드화) / naggy: 직업·자격(오늘의집 FTC)·평수 등 구체 정보 | `•` 글머리 안 추가. 구체 정보(평수·연식) 넣기. 링크 안내를 "삐삐템 모음 ⇩"처럼 이름 붙이기. 이메일은 소개글 또는 연락처 버튼 |
| 하이라이트 | wooyea: 제품 사진 커버 + 제품명 그대로(=리빙템 리뷰 아카이브), 많음 / naggy: **단색 원**(흰·버건디·핑크·연두) + 영문 대문자(Blog·ROOM·THINGS) | 단색 원 안 추가(가장 간단, 사진 불필요). 리빙템 리뷰가 쌓이면 제품별 하이라이트 추가 |
| 피드/캐러셀 | wooyea: 사진 아래 어두운 그라데이션 + **작은 색 라벨(분홍/연두 박스)** + 흰 굵은 2줄 제목 / naggy: 사진 + 작은 라벨 + 세리프·이탤릭 제목, 영문 보조 / bami: 손글씨풍 글씨 | → **캐러셀 세션에 전달** |

## 지금까지 결정·제안 (사용자 확정 전)

### 프로필 텍스트 제안
- 이름 칸: `삐삐커플 | 셀프인테리어 · 리빙템` (검색 키워드 넣기, 특수문자 빼기)
- **✅ 소개글 확정 (12-15, home.and.peace형, 63자)** — 구분선·금액 줄 뺌:
  ```
  30대 커플의 구축 아파트 반셀프 인테리어 ⋆｡˚
  셀인 순서부터 을지로 자재 구매처까지
  우리집 자재·제품 정보 ⤵
  ```
- (이전) 소개글 (12-08 수정: 이모티콘 빼고 줄 구분선 넣기로 함, 안 1/안 2 선택 대기):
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
- 사용자가 레퍼런스 3장 제공(오늘의집 피드, 본인 블로그형 커버 2장) → "이런 느낌으로도, 트렌디하게"
- 3차 (`preview/v3_e~g.jpg`, 원본 9:16 한 장씩 `v3_*_full.jpg`): E 매거진 피드(사진 꽉+흰 글씨 2줄+해시태그) / F 블로그 포스트 왼쪽 정렬 / G 블로그 포스트 가운데 정렬(연도·얇은 큰 제목·동그란 프로필·사진 2장)
  - 사진은 사용자가 준 블로그형 커버 캡처에서 잘라낸 것(`src/u_*.jpg`) — 해상도 낮음, 실제는 원본으로. 제목·해시태그는 예시 문구
- **12-09 방향 변경: home.and.peace 스타일** (프로필 세션 전달) → 2차 A~D는 보류, 3차 E~G도 참고용
- 4차 = 템플릿 (`src/cover_tpl.html` + `src/cover.js`), 샘플 `preview/v4_tpl1.jpg`·`v4_tpl2.jpg`, 9:16+그리드 비교 `preview/v4_sheet.jpg`
  - ① 제목형: 위 1/3 가운데 2~3줄, Pretendard Black 92px, 행간 1.04, 흰색+은은한 그림자. `node src/cover.js l=1 photo=사진.jpg t="첫줄/둘째줄/셋째줄" out=a.png`
  - ② 시리즈형: 좌하단 `Ep.01`(ExtraBold 128px) + 부제 2줄(Black 72px). `node src/cover.js l=2 photo=사진.jpg ep=01 s="부제1/부제2" out=b.png`
  - 옵션 `pos="50% 30%"`(사진 위치), `y=`(제목 세로 위치), `guide=1`(그리드 3:4 잘림선). 제목은 3:4 크롭(위아래 240px) 안에 들어가게 배치
  - 샘플 사진은 사용자 캡처에서 자른 쇼룸 사진(저화질) — **실제 집 사진(밝은 실내) 받기 필요**. 샘플 문구는 예시
- 12-08: 커버 제작을 커버 전용 세션으로 분리 → **12-10: 다시 프로필 세션으로 통합**
- **12-09: 방향 변경 — home.and.peace 스타일(실사 꽉 채움 + 흰 글씨 작게). A~D는 보류** (프로필 세션은 소개글·하이라이트 담당)
- 주의: 시안 사진(`src/f*.jpg`)은 방산 스토리보드에서 자른 저화질 임시 컷. B의 '리빙템' 카드에 에스피전기 간판이 들어가 있어 제목과 안 맞음 → 템플릿엔 원본 사진

### 하이라이트 커버 — 12-08 확정 → 12-09 레퍼런스 변경으로 재검토
- 12-09 제안: home.and.peace처럼 **집 사진 커버**, 3개 `구매처 정보 / 셀인 순서 / Q&A`. 사진 받으면 1080×1920 중앙 정사각 크롭으로 제작. 아이콘판은 사진 없을 때 대안

- 12-09 추가 시안 (아이콘만, 선 얇고 작게): `preview/hl2_preview.jpg`, 업로드용 `highlight/h{1,2,3}_{1..5}.png`, 렌더 `node src/shot_hl2.js` (`src/hl2.html`)
  - H1 멀티 뉴트럴(벽 #f4f1ec·린넨 #e6ddd0·원목 #c9b08f·월넛 #8a6f55·차콜 #2e2b28) / H2 화이트+얇은 선 / H3 차콜+크림
  - 하이라이트 이름 앞에 🏷️ 붙이면 레퍼런스와 같은 느낌

- 12-09 손그림 시안 (사용자가 원한 건 jubilee_ssu 하이라이트 느낌 — 흰 바탕 + 색연필풍 일러스트, 이름은 '–'): `preview/hl3_preview.jpg`, 렌더 `node src/shot_hl3.js` (`src/hl3.html?s=pc|wc|cr`, SVG 질감 필터)
  - 3가지 재료: 색연필 `highlight/draw_*.png`·`preview/hl3_pc.jpg` / 수채화 `draw_wc_*`·`hl3_wc.jpg` (번짐·가장자리 물 고임·연필 밑선) / 크레파스 `draw_cr_*`·`hl3_cr.jpg` (결 있는 거친 질감·진한 색·두꺼운 선)
  - 그림: 페인트 롤러 / 차양 있는 시장 가게(빨간 박스) / 스위치+가격표 / 주름 갓 조명 / 말풍선 — 레퍼런스 그림(토스트·집)은 따라 그리지 않음
  - 한계: 코드로 만든 질감이라 진짜 색연필보다 깔끔함. 더 손맛을 원하면 직접 그리거나 이미지 생성 도구 사용 검토
  - 레퍼런스 스크린샷 `reference/jubilee_ssu.png`

- **12-15 믹스 시안 M1~M4** (C1~C3 섞기, 인테리어 = 화이트 + 라이트우드 포인트): `preview/hl5_mix.jpg`, 업로드용 `highlight/mix_m{1..4}_{1..4}.png`, `node src/shot_hl5.js`
  - M1 화이트&우드(#f1ede6 #e0c7a0 #b98f5e #a7b297) / M2 우드+파스텔+버건디 / M3 우드+톤다운 핑크·그린 / M4 우드 톤 그라데이션
- **12-15 사용자: C1이 좋은데 너무 많음 → 4개로 축소안** `preview/hl4_c1_4.jpg`, 업로드용 `highlight/color4_{1..4}.png` (`node src/shot_hl4_final.js`)
  - 셀인 순서(린넨 #e8dccb) / **자재·구매처**(원목 #b58a5f, 을지로·방산+자재·가격 합침 — 콘텐츠가 늘 겹쳐서) / 리빙템(버건디 #6b2e2a) / Q&A(세이지 #8e9a7a). 흰 원은 배경에 묻혀 뺌
- 12-15 단색 원 시안 (naggyshome처럼 색만): `preview/hl4_color.jpg`, 업로드용 `highlight/color_c{1,2,3}_{1..5}.png`, 렌더 `node src/shot_hl4.js` (`src/hl4.html`)
  - C1 리빙 뉴트럴(흰·린넨·원목·버건디·세이지) / C2 포인트 컬러(흰·버건디·핑크·형광연두·그린, 이름 영문 대문자) / C3 톤다운 파스텔

(12-08 아이콘판)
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
| `src/cover_tpl.html` · `src/cover.js` | **릴스 커버 템플릿** (①제목형/②시리즈형) — 사용법은 위 4차 항목 |
| `src/covers3.html` | 3차 커버 시안 (`?c=e..g`, `&full=0..2` 원본 9:16 한 장). 렌더: `node src/shot4.js` |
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



===== 파일: reels/bangsan/caption.md =====

# 캡션 — 방산시장 스위치 숨은 판매처 (에스피전기)

근거: **최종본** `final/bangsan_final.mp4`(25.5초) 기준 `subtitles_final.md` (제목 + 자막 14줄, 12-13 확정)

> ✅ 12-13 사용자 요청으로 가격 비교 줄 삭제 → 캡션에 가격 단정 없음.

## 영상 흐름 요약 (최종본 25.5초)

| 구간 | 자막 # | 내용 |
|---|---|---|
| 제목 | 0–1.4s | **방산시장 / 스위치 숨은 판매처** |
| 훅 | 1–3 | 르그랑 사러 방산시장 가면 → 다들 삼원전기 가시죠? → 더 싸게 파는 숨은 판매처 있어요 |
| 이동 | 4–7 | 예전 자리엔 이전 안내문만 → 화살표 따라 → 골목 안쪽으로 쭉 → 간판 사이 빨간 글씨 |
| 도착 | 8–9 | 드디어 도착, 문에 빨간 글씨 보이면 성공 |
| 정보 | 10–13 | 르그랑 대부분 다 있음 → 없는 제품도 보여드리면 주문 → 르그랑 기준 삼원전기보다 저렴했어요 |
| 마무리 | 14 | 저장해두고 방산시장 갈 때 꺼내보세요 |

이전 초안과 달라진 점: 영상 첫 화면에 제목 **"방산시장 / 스위치 숨은 판매처"**가 생겨서, 첫 줄을 제목과 같은 말("스위치 숨은 판매처")로 시작하게 바꿨어요.

## 최종 캡션 (짧은 버전, 12-13)

```
방산시장 스위치, 다들 삼원전기만 가시죠?🙋🏻‍♀️
골목 안 숨은 르그랑 판매처 있어요🙄

📍 에스피전기 / 서울 중구 을지로33길 36
화살표 따라 골목 안쪽, 문에 빨간 글씨 보이면 도착!

르그랑 제품 대부분 있고, 없는 건 주문해주십니다💡

"르그랑" 댓글 남기면 정보 보내드려요💛
저장해두고 방산시장 갈 때 꺼내보세요 📌

______________________________________

➿ 반셀프로 2천만원 아낀 썰 풀어드립니다😎
📮@bbibbi_around 팔로우하고 정보 챙겨가세요.

#방산시장 #르그랑스위치 #셀프인테리어 #을지로
```

- 12-13 사용자 요청 "너무 길지 않게" → 찾는 법 3줄을 1줄로, 정보 2줄을 1줄로 합침
- "궁금한 점 댓글" 줄은 뺌. 계정 하단 고정 문구(➿ 반셀프… / 📮 팔로우…)는 사용자 요청으로 다시 넣음
- 해시태그 4개(#르그랑콘센트 뺌)

## 첫 줄 후보 3개

| | 유형 | 후보 | 메모 |
|---|---|---|---|
| A ✅ | 질문형 + 제목 연결 | 방산시장 스위치, 다들 삼원전기만 가시죠? / 골목 안 숨은 르그랑 판매처 알려드릴게요 | **선택.** 제목("방산시장 / 스위치 숨은 판매처")과 자막 2번을 그대로 이어서, 영상 첫 화면과 같은 이야기. 가격 단정 없음 |
| B | 비밀 공개형 | 삼원전기 말고, 방산시장 골목 안 숨은 르그랑 판매처 있어요 | 무난하지만 제목의 "스위치"가 빠짐 |
| C | 손해 강조형 | 르그랑, 삼원전기에서만 사면 ○○원 더 낼 수도 있어요 | 가격 근거가 있을 때만 |

## 점검표 결과

- [x] 첫 줄이 영상 첫 장면과 같은 이야기 — 제목 "스위치 숨은 판매처" + 자막 2번
- [x] 4가지 포함 — 어그로(1줄) / 주제(2줄: 숨은 르그랑 판매처) / 정보성(📍 가게·주소·찾는 법, 대부분 있음·없는 건 주문, 찾아가는 법) / CTA(저장 + "르그랑" 댓글)
- [x] 가게 이름 "에스피전기", 주소는 이전 표기 `서울 중구 을지로33길 36 (방산시장)` 그대로 (영상 자막엔 주소 없음)
- [x] 영상에 없는 사실 없음 — 가격 안 씀, 영업시간·전화번호 안 씀
- [x] "최저가" 단정 없음 (영상 제목도 "숨은 판매처"로 바뀜)
- [x] 캡션엔 가격 비교 없음 (가격 줄 삭제). 단, 영상 자막 3·13번의 "삼원전기보다 저렴"은 사용자가 그대로 확정
- [x] 협찬 아님 (12-13 사용자 확인) → 표기 불필요
- [x] CTA 주목적 1(저장 📌, 자막 14번) + 보조 1("르그랑" 댓글)
- [x] 해시태그 4개

## 확인이 필요한 사실

1. ~~가격 근거~~ — 캡션에서 가격 줄 삭제(12-13). 영상 자막 13번 비교 문장은 남아 있음.
2. ~~협찬 여부~~ — ✅ 협찬 아님.
3. ✅ **"르그랑" 댓글 → DM 보냄.** DM 문구·정보는 노션 페이지(비공개 초안) "방산시장 르그랑 릴스 — '르그랑' 댓글 DM 정보": https://app.notion.com/p/4354d03824698153b0f8ce0f87ae6f77 (영업시간·휴무일·지도 링크는 아직 빈칸)
4. **상호 표기** — 삼원전기 / 삼원상사 중 정확한 이름 확인.
5. **전화번호(2265-3933)·영업시간** — 자막에 없어서 안 넣었어요. 넣고 싶으면 📍 줄 아래에 추가.



===== 파일: reels/bangsan/cuts.md =====

# 컷 목록

전체 26.9초 · LIVE = 라이브포토 영상(원래 속도) · 사진 = 정지 사진

| # | 시간 | 종류 | 파일 |
|---|---|---|---|
| 1 | 0.0–0.5s | LIVE | IMG_0523s |
| 2 | 0.5–3.0s | 사진 | IMG_0662 |
| 3 | 3.0–3.5s | LIVE | IMG_0171 |
| 4 | 3.5–4.0s | LIVE | IMG_0173 |
| 5 | 4.0–4.6s | LIVE | IMG_0655 |
| 6 | 4.6–7.2s | 사진 | IMG_0657 |
| 7 | 7.2–8.6s | 사진 | IMG_0656 |
| 8 | 8.6–10.0s | 사진 | IMG_0525 |
| 9 | 10.0–11.3s | 사진 | IMG_0654 |
| 10 | 11.3–12.6s | 사진 | IMG_0658 |
| 11 | 12.6–14.3s | LIVE | IMG_0659 |
| 12 | 14.3–15.8s | 사진 | IMG_0661 |
| 13 | 15.8–17.3s | 사진 | IMG_0660 |
| 14 | 17.3–18.6s | 사진 | IMG_0666 |
| 15 | 18.6–19.9s | 사진 | IMG_0663 |
| 16 | 19.9–21.3s | 사진 | IMG_1601 |
| 17 | 21.3–23.9s | 사진 | IMG_1600 |
| 18 | 23.9–26.9s | 사진 | IMG_0662 |

## 없는 장면 (찾아서 보내주세요)

- **1번 컷 근처**: 삼원전기 사진, 라이브 더 보내주세요 (지금 0.5초 1개)
- **가격 비교 자리**: 가격 근거 삼원전기 가격표, 견적 에스피전기 영수증

## 받았지만 안 쓴 소재

- IMG_0524
- IMG_0669
- IMG_0667



===== 파일: reels/bangsan/dm.md =====

# "르그랑" 댓글 DM (방산 릴스)

## 팔로워 공유용 노션 페이지
- 제목: 방산시장 숨은 르그랑 판매처 — 에스피전기
- https://app.notion.com/p/4354d03824698153b0f8ce0f87ae6f77
- **현재 비공개 초안** → 사용자가 노션에서 공유 → "웹에 게시"를 켜고, 그 공개 링크를 DM에 넣어야 함
- 내용: 가게 정보(이름·주소·전화) / 찾아가는 법 5단계 / 알아두면 좋은 점(르그랑 대부분 있음, 없는 제품도 보여드리면 주문, 영업시간은 전화 확인). 가격 비교 없음

## DM 문구 (확정용, 12-13)

### 기본 (첫 DM)
```
안녕하세요! 댓글 남겨주셔서 감사해요😊

방산시장 숨은 르그랑 판매처 정보예요👇
📍 에스피전기 (방산시장 골목 안)
☎️ 02-2265-3933

찾아가는 법이랑 알아두면 좋은 점은
여기 정리해뒀어요👉 <노션 링크>

가기 전에 전화로 영업시간 한 번 확인하세요!
인테리어 준비 화이팅이에요🙌
```

### 짧은 버전 (빠른 답장용)
```
댓글 감사해요😊 방산시장 숨은 르그랑 판매처 정리해뒀어요👉 <노션 링크>
가기 전에 영업시간은 전화(02-2265-3933)로 확인하고 가세요!
```

### 자주 올 질문 답장
- 가격 물어보면: `가격은 제품·시기마다 달라서 매장에 직접 물어보시는 게 제일 정확해요!`
- 없는 제품 물어보면: `매장에 없는 제품도 사장님께 보여드리면 주문해주십니다!`
- 주차·영업시간: `영업시간은 전화로 한 번 확인해주세요!` (확인되면 여기와 노션에 추가)

## 운영 메모 (공개 페이지엔 안 넣음)
- "르그랑" 댓글 단 사람에게만 보내기
- 인스타 '빠른 답장'에 DM 문구 저장해두면 편함
- 영업시간·휴무일·주차·지도 링크 확인되면 노션 페이지 "가게 정보"에 추가
- 정보 근거: 가게 이름(영상 간판·자막), 주소(이전 자막·캡션), 전화(간판 T.2265-3933), 찾는 법·제품 정보(최종 자막 4–12번)



===== 파일: reels/bangsan/narration.md =====

# 녹음 대본 — 르그랑 숨은 최저가 판매처

**녹음 방법**
- 핸드폰 음성 메모로 **한 번에 전부** 녹음해 주세요. 파일 하나면 돼요.
- 문장 번호가 바뀔 때마다 **1초 정도 쉬어** 주세요. 그 쉬는 곳에서 장면이 자동으로 나뉘어요.
- 번호와 괄호 안 설명은 읽지 마세요.
- 조용한 곳에서, 입에서 핸드폰을 한 뼘 정도 떨어뜨리고 녹음하세요.
- 전체 25~30초가 목표예요. 평소 말하는 속도보다 아주 조금 빠르게 읽으면 딱 맞아요.

---

**1** (표지 · 지하철 출구 → 방산시장 입구 · 약 5초)
> 르그랑 스위치, 아직도 인터넷 최저가만 찾고 계세요? 제가 발품 팔아 찾은 숨은 판매처 알려드릴게요.

*(1초 쉬기)*

**2** (골목 → 간판 · 약 4초)
> 을지로 방산시장 골목 안쪽에 있는 에스피전기예요.

*(1초 쉬기)*

**3** (이전 안내문 → 입구 → 가게 문 · 약 5초)
> 가게를 옮겨서 예전 자리엔 안내문만 붙어 있어요. 골목 안으로 쭉 들어오세요.

*(1초 쉬기)*

**4** (르그랑 진열장 · 약 4초)
> 안에 들어가면 르그랑 스위치랑 콘센트가 벽 한가득이에요.

*(1초 쉬기)*

**5** (마무리 · 약 6초)
> 위치랑 가격 정보 필요하신 분들은 댓글에 르그랑 남겨주세요. 저장해두고 방산시장 갈 때 꺼내 보세요.

---

## 선택: 가격 비교 문장 (직접 비교한 가격이 있을 때만)

4번과 5번 사이에 넣으면 "최저가"의 근거가 생겨요. 넣으실 거면 미리 알려 주세요. 장면을 하나 더 만들어 둘게요.

> 인터넷에서 ○○원 하던 ○○를, 여기선 ○○원에 샀어요.

## 1차 대본에서 고친 점

| 고친 곳 | 전 | 후 | 이유 |
|---|---|---|---|
| 1번 | 르그랑 숨은 최저가 판매처, 알려드릴게요 | 아직도 인터넷 최저가만 찾고 계세요? … 숨은 판매처 | 첫 문장을 질문으로 시작해야 스크롤이 멈춰요. 가격 근거가 없으니 나레이션에서는 "최저가"라고 단정하지 않았어요 |
| 2번 | 을지로 방산시장 골목 안쪽에 있는 에스피전기예요 | 그대로 | — |
| 3번 | …안내문만 있으니까, 골목 안으로… | 문장을 둘로 나눔 | 한 문장이 길어서 녹음할 때 숨이 차요 |
| 5번 | 위치랑 정보 | 위치랑 **가격** 정보 | 주제가 최저가라서, 댓글로 받고 싶은 정보가 가격이에요 |

표지 문구 "르그랑 숨은 최저가 / 판매처 공개"는 주제대로 그대로 뒀어요. 가격 비교 근거가 없으면 "르그랑 숨은 판매처 / 싸게 사는 곳"으로 바꾸는 걸 권해요.



===== 파일: reels/bangsan/narration_user.md =====

# 녹음 대본 — 자막 그대로 (사용자 편집본 25초)

- 녹음 속도: 1.4~1.7배 예정
- 받은 음성에 맞춰 자막 타이밍을 다시 맞춰요

르그랑 사러 방산시장 가면
다들 삼원전기 가시죠?
더 싸게 파는 숨은 판매처 있어요
예전 자리엔 이전 안내문만
에스피전기 화살표 따라
골목 안쪽으로 쭉
간판 사이 빨간 글씨 찾으면
드디어 도착
문에 빨간 글씨 보이면 정답
르그랑 제품 대부분 다 있고
없는 제품도 사장님께 보여드리면
주문해주신대요
삼원전기보다 저렴했어요
저장해두고 방산시장 갈 때 꺼내보세요



===== 파일: reels/bangsan/narration_v2.md =====

# 나레이션 수정본 (12-13) — 제목 "방산시장 / 스위치 숨은 판매처"에 맞춤

CapCut TTS(기존과 같은 목소리, 1.4~1.7배속)로 **바뀐 줄만** 녹음해서 보내주면, 기존 녹음의 그 자리와 바꿔 넣음.

| # | 기존 | 새 문장 | 녹음 |
|---|---|---|---|
| 1 | 르그랑 사러 방산시장 가면 | **방산시장 숨은 르그랑 판매처 알려드릴게요** | 새로 |
| 2 | 다들 삼원전기 가시죠? | **다들 삼원전기만 아시죠?** | 새로 |
| 3 | 더 싸게 파는 숨은 판매처 있어요 | **골목 안쪽에 숨은 가게가 있어요** | 새로 |
| 4–12 | (그대로) | | 그대로 |
| 13 | 르그랑 기준 삼원전기보다 저렴했어요 | **A) 르그랑 찾으시면 여기 꼭 들러보세요** (가격 근거 없을 때) / B) 기존 유지 (같은 제품 가격 비교 근거 있을 때) | A면 새로 |
| 14 | 저장해두고 방산시장 갈 때 꺼내보세요 | (그대로) | 그대로 |

- 3번에서 "더 싸게"를 뺀 이유: 가격 비교 근거가 아직 없어서. 근거가 생기면 "삼원전기보다 싸게 파는 곳이에요" 같은 문장으로 되돌릴 수 있음.



===== 파일: reels/bangsan/notion_draft.md =====

# 노션 페이지 초안 — 방산시장 숨은 르그랑 판매처 (에스피전기)

> 준비 단계 초안. 조율 세션이 최종 자막·캡션을 보내면 그 내용으로 맞춘 뒤 노션에 비공개 초안으로 만들어요.
> `○○` = 아직 확정 안 된 값. 근거 없는 값은 채우지 않아요.

> **12-13 정리:** 실제 노션 페이지는 인스타 세션이 만든 https://app.notion.com/p/4354d03824698153b0f8ce0f87ae6f77 ("방산시장 숨은 르그랑 판매처 — 에스피전기", 비공개 초안) 하나로 가요. 새 페이지 안 만듦. DM 문구는 `reels/bangsan/dm.md`.
> 이 초안에만 있고 노션 페이지엔 없는 것 (사용자가 합치라고 하면 보완):
> 1. 체감 가격 한 줄 "르그랑 기준 저렴하게 느껴졌어요" + "가격은 시기마다 달라질 수 있어요"
> 2. 팁: 사고 싶은 제품 사진·모델명 캡처해 가기 / 같은 제품으로 두 가게 비교해보고 사기
> 3. 영상·사진: 릴스 링크, 찾아가는 법 단계별 캡처
> 4. 방문일
> 노션 페이지 문구 수정 필요: "사장님께 보여드리면 **주문해주세요**" → "주문해주십니다" (최종 자막 12번)

---

**제목:** 방산시장 숨은 르그랑 판매처, 에스피전기 찾아가는 법

**요약 (콜아웃 💡)**
르그랑 사러 방산시장 가면 다들 삼원전기로 가시죠? 골목 안쪽에 르그랑 판매처가 하나 더 있어요.
제품은 대부분 다 있고, 없는 제품도 사장님께 보여드리면 주문해주십니다.
제가 갔을 때는 르그랑 기준 저렴하게 느껴졌어요. (가격 수치는 근거가 없어 넣지 않음 — 12-13 사용자 요청)

## 📍 방문 정보
| 항목 | 내용 |
|---|---|
| 가게 | 에스피전기 |
| 주소 | 서울 중구 을지로33길 36 (방산시장) |
| 전화 | ○○ (HANDOFF에 2265-3933 있음 — 게시 여부 확인 필요) |
| 영업시간·휴무 | ○○ |
| 방문일 | ○○ |

## 🚶 가는 길
1. 예전 자리엔 이전 안내문만 붙어 있어요.
2. 안내문 화살표를 따라가세요.
3. 골목 안쪽으로 쭉 들어가세요.
4. 간판 사이 빨간 글씨를 찾으세요.
5. 문에 빨간 글씨로 '에스피전기'가 보이면 도착!
(각 단계 옆에 영상 캡처 자리)

## 🛒 가격
르그랑 기준 저렴하게 느껴졌어요.
> 가격은 시기마다 달라질 수 있어요. 가기 전에 비교해보세요.

## 💡 팁
- 르그랑 제품은 대부분 다 있어요.
- 없는 제품은 사진·모델명을 사장님께 보여드리면 주문해주십니다.
- 사고 싶은 제품 사진·모델명을 캡처해 가면 편해요.
- 같은 제품으로 두 가게 가격을 비교해보고 사세요.

## 🎬 영상 / 사진
- 인스타 릴스 링크: ○○
- 사진 자리: 이전 안내문 / 화살표 / 골목 / 간판 / 매장 내부

---
@bbibbi_around · 반셀프 인테리어 기록
(협찬이면 맨 위에 #광고 표기 — 여부 ○○)



===== 파일: reels/bangsan/subtitles.md =====

# 영상 자막 타임라인 — bangsan_v2.mp4

전체 길이: 26.9초 · 무음(음악은 앱에서 추가) · **자막 제안 — 아직 영상에 안 넣음** (TEXT=1로 빌드하면 들어가요) · 프레임 19컷은 storyboard.jpg 순서와 같아요

| # | 시간 | 장면 | 큰 키워드 | 자막 |
|---|---|---|---|---|
| 1 | 0.0–1.5s | a | 르그랑 | 다들 삼원전기 가시죠? |
| 2 | 1.5–3.0s | a | 르그랑 | 더 싸게 파는 곳 있어요 |
| 3 | 3.0–4.0s | b | 방산시장 | 방산시장 도착 |
| 4 | 4.0–4.6s | b | 방산시장 | 골목 안쪽으로 쭉 |
| 5 | 4.6–5.9s | b2 |  | 간판 사이에 숨어 있어요 |
| 6 | 5.9–7.2s | b2 |  | 빨간 글씨 에스피전기 |
| 7 | 7.2–8.6s | c |  | 예전 자리엔 이전 안내문만 |
| 8 | 8.6–10.0s | c |  | 골목 안으로 들어오래요 |
| 9 | 10.0–11.3s | c2 |  | 모퉁이 화살표 보이면 |
| 10 | 11.3–12.6s | c2 |  | 따라서 쭉 |
| 11 | 12.6–14.3s | d |  | 드디어 도착 |
| 12 | 14.3–15.8s | d | 에스피전기 | 을지로33길 36 |
| 13 | 15.8–17.3s | d | 에스피전기 | 문에 빨간 글씨 보이면 정답 |
| 14 | 17.3–18.5s | e |  | 들어가자마자 |
| 15 | 18.5–19.9s | e |  | 르그랑 스위치·콘센트가 |
| 16 | 19.9–21.3s | e |  | 벽 한가득 쌓여 있어요 |
| 17 | 21.3–22.3s | e |  | 사장님이 바로 꺼내주셨어요 |
| 18 | 22.3–23.9s | e | 비 교 | 삼원전기보다 저렴했어요 |
| 19 | 23.9–26.9s | f |  | 저장해두고 방산시장 갈 때 꺼내보세요 |



===== 파일: reels/bangsan/subtitles_final.md =====

# 최종 자막 (확정 12-13)

영상: `reels/bangsan/final/bangsan_final.mp4` (25.5초, 1080×1920 30fps, 사용자 음성 + 자막, BGM 없음 — 인스타 앱에서 추가)

제목(0–1.4s): **방산시장 / 스위치 숨은 판매처**

| # | 시간 | 자막(=나레이션) |
|---|---|---|
| 1 | 1.5–3.2s | 르그랑 사러 방산시장 가면 |
| 2 | 3.2–4.7s | 다들 삼원전기 가시죠? |
| 3 | 4.7–6.7s | 더 싸게 파는 숨은 판매처 있어요 |
| 4 | 6.7–8.6s | 예전 자리엔 이전 안내문만 있어요 |
| 5 | 8.6–9.8s | 화살표 따라 |
| 6 | 9.8–11.4s | 골목 안쪽으로 쭉 들어가세요 |
| 7 | 11.4–13.2s | 간판 사이 빨간 글씨 찾으면 |
| 8 | 13.2–14.4s | 드디어 도착! |
| 9 | 14.4–16.1s | 문에 빨간 글씨 보이면 성공~ |
| 10 | 16.1–17.8s | 르그랑 제품 대부분 다 있고 |
| 11 | 17.8–19.8s | 없는 제품도 사장님께 보여드리면 |
| 12 | 19.8–21.0s | 주문해주십니다 |
| 13 | 21.0–23.1s | 르그랑 기준 삼원전기보다 저렴했어요 |
| 14 | 23.1–25.0s | 저장해두고 방산시장 갈 때 꺼내보세요 |

## 아직 비어 있거나 근거가 필요한 것
- 13번 "르그랑 기준 삼원전기보다 저렴했어요": 같은 제품 두 가게 가격 근거(영수증·사진) 아직 없음. 사용자가 이 문장 그대로 확정
- caption.md의 가격 `○○원` 자리: 실제 가격 미입력
- 상호 표기: 삼원전기(사용자가 '삼원상사'라고도 씀) 확인 필요
- 영업시간·휴무일·협찬 여부: 미확인



===== 파일: reels/bangsan/subtitles_user.md =====

# 자막 체크 — 사용자 편집본 기준

영상: 사용자가 만든 라이브 편집본 25.0초 (컷·순서 그대로. 음성은 문장별로 컷에 대략 맞추고 문장 사이 0.6초 이내. 원래 영상 소리 없음)

| # | 시간 | 큰 키워드 | 자막 |
|---|---|---|---|
| 1 | 0.0–1.5s |  |  |
| 2 | 1.5–3.2s |  | 르그랑 사러 방산시장 가면 |
| 3 | 3.2–4.7s |  | 다들 삼원전기 가시죠? |
| 4 | 4.7–6.7s |  | 더 싸게 파는 숨은 판매처 있어요 |
| 5 | 6.7–8.6s |  | 예전 자리엔 이전 안내문만 있어요 |
| 6 | 8.6–9.8s |  | 화살표 따라 |
| 7 | 9.8–11.4s |  | 골목 안쪽으로 쭉 들어가세요 |
| 8 | 11.4–13.2s |  | 간판 사이 빨간 글씨 찾으면 |
| 9 | 13.2–14.4s |  | 드디어 도착! |
| 10 | 14.4–16.1s |  | 문에 빨간 글씨 보이면 성공~ |
| 11 | 16.1–17.8s |  | 르그랑 제품 대부분 다 있고 |
| 12 | 17.8–19.8s |  | 없는 제품도 사장님께 보여드리면 |
| 13 | 19.8–21.0s |  | 주문해주십니다 |
| 14 | 21.0–23.1s |  | 르그랑 기준 삼원전기보다 저렴했어요 |
| 15 | 23.1–25.0s |  | 저장해두고 방산시장 갈 때 꺼내보세요 |



===== 파일: reels/siotu/narration.md =====

# 시오튜 릴스 — 전체 자막(=나레이션) 초안 v4 (12-15)

주제: **셀프 인테리어 필수코스** · 가게 이름 안 말함 · 댓글 유도 → DM
영상: `build/siotu_clean.mp4` 약 34.9초, 19컷, 자막·소리 없음. 고쳐서 CapCut TTS(1.4~1.7배속)로 녹음 → 음성에 맞춰 자막 넣음.

| # | 자막 | 장면 (시간 대략) |
|---|---|---|
| 1 | 셀프 인테리어 한다면 여기 꼭 가보세요 | 간판·대리석 외벽, 건물 외관 (0–2.9s) |
| 2 | 욕실이 실제처럼 통째로 시공돼 있어요 | 욕실 부스 걸어가기 (2.9–6.9s) |
| 3 | 사진으로만 보던 타일, 크기 그대로 보고 | 세면대 2개 부스, 화이트 타일 부스 (6.9–10.6s) |
| 4 | 우리 집 욕실 미리 그려볼 수 있어요 | 회색 대형타일 욕실 (10.6–12.1s) |
| 5 | 주방부터 변기, 수전까지 줄지어 있고 | 노란 주방·변기 복도·수전 복도 (12.1–15.4s) |
| 6 | 스위치도 컬러별로 골라보고 | 컬러 스위치 진열판 (15.4–16.8s) |
| 7 | 타일 샘플은 벽 한가득이에요 | 타일 매장 전경 (16.8–19.8s) |
| 8 | 조명 색온도별로 비춰보면 | 색온도 라이트 (벽지·상판·타일) (19.8–24.6s) |
| 9 | 우리 집 조명에서 어떻게 보일지 알 수 있어요 | 〃 |
| 10 | 실리콘 색, 필름 조합까지 대보고 | 실리콘 색상표, 필름 샘플북을 타일에 (24.6–28.3s) |
| 11 | 욕실 소품, 조명 구경도 쏠쏠해요 | 소품 선반, 물결 벽등 (28.3–31.7s) |
| 12 | 위치 궁금하면 댓글에 '쇼룸' 남겨주세요 | 복도 (31.7–34.9s) |
| 13 | 저장해두고 인테리어 전에 꼭 들러보세요 | 〃 |

## v3에서 바꾼 점 (영상 내용·장소 특징 반영)
- 2·3·4: '시공 부스' 특징을 살림. 실제 크기로 깔린 대형 타일을 보면서 우리 집을 상상할 수 있다는 점이 이 장소의 핵심이라 두 줄로 풀어 씀.
- 5: 영상에 노란 주방 디스플레이가 있어서 '주방'을 넣음.
- 8·9: 색온도 라이트가 '우리 집 조명에서 어떻게 보일지' 확인하는 용도라는 걸 설명. 셀프 인테리어하는 사람한테 실제로 쓸모 있는 팁.
- 10: 실리콘 색상표와 필름 샘플 장면을 한 줄로 합침.
- 차 안에서 찍은 간판 영상은 뺌(12-15 사용자 요청). '타일, 도기, 욕실용품 다 있는 쇼룸이에요' 줄은 v4에서 뺀 그대로.

## 안 쓰는 말
가게 이름, '하남 최대', '예약 없이', 영업시간, 가격. 댓글 키워드 '쇼룸'은 바꿔도 됨.



===== 파일: reels/siotu/photos.md =====

# 시오튜 소재 목록 (드라이브 '시오튜' 폴더)
| 파일 | 내용 |
|---|---|
| v0737 | (영상) |
| p0738 | Siotu 간판 기둥 (차 유리 너머, 반사 있음) |
| p0739 | 간판 + 야외 대형 대리석 타일 전시 벽, 주차된 차 |
| p0740 | 흰 건물 외관, 바닥 파란 타일, 큰 창 |
| p0741 | 입구 유리문 (유리에 촬영자 반사) |
| p0746 | 욕실 선반 디스플레이, 대리석 벽 |
| p0742 | 실내 입구, 바닥 Siotu 매트 "Where you stay in, under the roof." |
| p0743 | 회색 대형 석재 타일 벽, 펜던트 조명, 소품 선반 |
| p0744 | 회색 석재 타일 벽 클로즈업, SOLD OUT 스티커 |
| p0745 | 쇼룸 복도, 양옆 욕실 부스, 대리석 벽 (대표 와이드컷) |
| p0748 | 세면대 2개 + 검정 타일 + 블랙 원형 거울, 테라스 창 |
| p0750 | 흰 사각 타일 욕실 부스, 유리블록 칸막이, 헤링본 바닥 |
| p0751 | 회색 석재 타일 욕실 부스, 세면대 2개, 간접조명 |
| p0752 | 노란 주방 싱크대 디스플레이 |
| p0753 | 도기(변기·세면대) 진열 복도, 빨간 바닥 |
| p0754 | Siotu X CLICK 스위치 진열판 + 타일 샘플 랙 (스위치!) |
| p0755 | Siotu X CLICK "클릭 스위치" 설명판 클로즈업 + 컬러 수납장 |
| p0756 | 컬러 스위치·콘센트 진열판 (다양한 색) + 타일 샘플 랙 |
| p0757 | 수전·샤워기 진열 복도 + 컬러 수납장 |
| p0758 | 물결 무늬 벽등, 손가락으로 가리킴 |
| p0759 | 물결 벽등 클로즈업 (손 없음) |
| p0760 | 자재 샘플북 테이블 (LX 에디톤 등), 뒤에 사람들 (얼굴 없음) |
| p0761 | 에디톤 벽바닥 일체형 샘플, 손가락으로 가리킴 |
| p0762 | 색온도 라이트(2700K~6000K)로 바닥재 샘플 비춰보기 |
| p0764 | 색온도 라이트로 벽지(페인팅) 샘플북 비춰보기 6색 |
| p0765 | 색온도 라이트 6색 동시, 벽지 샘플 "부드러운 질감" (좋은 컷) |
| p0767 | 필름 샘플북 Stone & Marble 페이지 넘기기 |
| p0768 | 상판(엔지니어드스톤) 샘플 + 라이트 |
| p0769 | 클라우드 화이트 타일 샘플 + 벽지 샘플 겹쳐보기 |
| p0770 | 같은 장면 (올고다 로카 샘플북) — 0769와 중복 느낌 |
| p0771 | 필름 샘플북 Solid 페이지, 손가락 |
| p0772 | 필름 샘플북 발렌 블랑/포그, 손가락 |
| p0774 | 도어 샘플 2장 손에 들고 비교 (가로, 흐림) |
| p0775 | 도어 샘플 Siotu 라벨 (기울어짐) |
| p0776 | 솔리드 도어 샘플 4색 나란히 (가로) |
| p0777 | 0776과 거의 같음 (가로) |
| p0778 | 벽지 샘플 들어 도어·우드 샘플과 맞춰보기 (손) |
| p0779 | 같은 조합, 크림화이트 도어 + 우드 2종 |
| p0782 | 아덱스 실리콘 색상표에 샘플 대보기 |
| p0783 | 실리콘 색상표 + 컬러 줄눈 샘플 (알록달록) |
| p0784 | 실리콘 색상표 진한 색 + 파란 타일 |
| p0785 | 타일 샘플 랙, SUN IVORY 라벨 600x600 |
| p0786 | 인조대리석 세면 상판 + 회색 타일 벽 + 스위치 |
| p0787 | TUDES 칫솔꽂이·욕실소품 진열 |
| p0788 | 포세린 세면대 상판 FRESNO WHITE 600x1200 라벨 |
| p0790 | 타일 랙 SETE BIANCO 612/66 라벨 |
| p0791 | PRA WHITE 88 타일 + 발렌 필름 샘플북 대보기 + 라이트 |
| p0792 | PRA WHITE 88 라벨 클로즈업 |
| p0793 | ADAM WHITE 88 타일에 발렌 필름 샘플북 대보기 |
| p0794 | ADAM WHITE 88 라벨 클로즈업 |
| p0795 | SLIB BIANCO 88 타일 + 필름 샘플북 |
| p0796 | SLIB BIANCO 88 라벨 클로즈업 |
| p0799 | RIVER WHITE 88 타일 + 필름 샘플북 |
| p0800 | 오피모 상판 샘플 (SK505/506) |
| p0801 | 같은 오피모 샘플, 손가락 |
| p0802 | ADAM WHITE 88에 아덱스 줄눈 241 Light Grey 대보기 (좋은 컷) |
| p0803 | PRA WHITE 88에 줄눈 248 Ivory 대보기 |
| p0804 | RIVER WHITE 88에 줄눈 241 Light Grey 대보기 |
| p0805 | 패턴 타일 + PALS 6601 (올려다본 각도) |
| p0806 | RIOMA WHITE 612/66 타일 랙 |
| p0808 | SETE BIANCO vs RIOMA WHITE 나란히 + 라이트 |
| p0809 | 인조대리석 샘플판 + 라이트로 타일 비춤 |
| p0810 | EX WHITE 99 타일 꺼내기 + 인조대리석 샘플판 |
| p0811 | EX WHITE 99 + 인조대리석 샘플판 (깨끗) |
| p0812 | SETE BIANCO에 줄눈 248 Ivory |
| p0813 | RIOMA WHITE에 줄눈 248 Ivory |
| p0814 | 타일에 줄눈 241 Light Grey (라벨 없음) |
| p0815 | PALS 6601에 줄눈 241 (기울어짐) |
| p0816 | PALS에 줄눈 241 클로즈업 |



===== 파일: reels/siotu/subtitles.md =====

# 시오튜 릴스 — 자막(음성 배치 결과)

영상 34.9초 · 앞 1.5초 비움(제목 자리) · Paperlogy 자막 · 원래 소리 없음(BGM은 사용자)

| # | 시간 | 자막 | 애니메이션 |
|---|---|---|---|
| 1 | 1.5–3.6s | 셀프 인테리어 한다면 여기 꼭 가보세요 | type |
| 2 | 3.6–6.3s | 욕실 시공 레퍼런스도 많고 | fade_up |
| 3 | 6.3–9.3s | 사진으로만 보던 타일, 크기 그대로 보고 | slide |
| 4 | 9.3–12.1s | 우리 집 욕실 미리 그려볼 수 있어요 | fade_up |
| 5 | 12.1–15.2s | 주방부터 변기, 수전까지 줄지어 있고 | type |
| 6 | 15.2–16.8s | 스위치도 컬러별로 골라보고 | slide |
| 7 | 16.8–19.6s | 타일 샘플은 벽 한가득이에요 | type |
| 8 | 19.6–21.3s | 조명 색온도별로 비춰보면 | fade_up |
| 9 | 21.3–24.5s | 우리 집 조명에서 어떻게 보일지 알 수 있어요 | slide |
| 10 | 24.5–27.5s | 실리콘 색, 필름 조합까지 대보고 | fade_up |
| 11 | 27.5–29.8s | 욕실 소품, 조명 구경도 쏠쏠해요 | type |



===== 파일: share/README.md =====

# 팔로워 공유자료 (리드마그넷) · 댓글/DM 응대 문구

> "댓글에 ○○ 적으면 자료 보내드려요" 같은 공유자료와 그 응대 문구를 모으는 폴더예요.
> 사용자는 **핸드폰으로만** 작업해요 → 만들기·고치기·보내기가 전부 폰에서 되는 방식만 써요.
> 규칙: 한국어 · 근거 없는 단정 금지("최저가", "더 저렴"은 가격 근거 있을 때만) · 협찬이면 #광고 · **계정 비밀번호는 절대 받지 않음**

- 담당 세션: 공유자료·댓글/DM 응대 세션 (HANDOFF.md 6번)
- 상태: **아이디어 3개 제안 → 사용자 선택 대기** (아래 4번)

---

## 1. 공유자료 형태 — 무엇으로 만들까

| 형태 | 폰에서 만들기 | 폰에서 보내기 | 받는 사람 | 고치기 | 판단 |
|---|---|---|---|---|---|
| **노션 공개 페이지** | ✅ 노션 앱 | 링크 복사 1번 | 앱 없이 브라우저로 열림 | 링크 그대로 두고 내용만 수정 | **기본으로 추천** |
| PDF 체크리스트 | ❌ 폰으로 만들기 어려움 (여기서 만들어 드림) | 파일은 DM 첨부가 불편 → 결국 링크로 보내야 함 | 다운로드 필요 | 고치면 파일 다시 올려야 함 | 인쇄·저장용 보조 |
| 구글드라이브 링크 | 드라이브 앱 업로드 | 링크 복사 | 열림 (권한 '링크가 있는 모든 사용자 보기'로) | 파일 교체 | PDF 담는 그릇 |

**추천 조합:** 노션 공개 페이지 1개를 본체로 → PDF가 필요하면 그 페이지 안에 첨부(또는 드라이브 링크).
DM에는 **노션 링크 하나만** 보내요. 링크가 안 바뀌니까 자료를 고쳐도 문구·자동화를 손댈 필요가 없어요.

- 노션은 기존 노션 세션처럼 **비공개 초안으로 먼저 만들고**, 사용자가 확인한 뒤 사용자가 직접 '웹에 게시'를 켜요.
- 공개 페이지에는 개인정보(전화번호·본인 집 주소·얼굴) 넣지 않아요. 가게 전화번호도 게시 여부 확인 후.

## 2. 댓글 키워드 → DM 문구 템플릿

키워드는 **짧고, 오타 나기 어렵고, 콘텐츠마다 다르게** 정해요 (자동화 도구가 키워드로 구분하니까).

| 콘텐츠 | 키워드 (안) | 보낼 자료 |
|---|---|---|
| 방산시장 르그랑 릴스 | `르그랑` (캡션에 이미 있음) | 아이디어 ① |
| 6월 1일 과세기준일 캐러셀 | `잔금` | 아이디어 ② |
| (아이디어 ③ 쓰면) | `셀인` | 아이디어 ③ |

### 캡션 CTA 한 줄

```
"르그랑" 댓글 남겨주시면 위치·찾는 법 정리한 페이지 DM으로 보내드려요💛
```

### 댓글에 공개로 다는 답 (3개 돌려쓰기 — 똑같은 문장 반복은 스팸처럼 보여요)

```
DM 보내드렸어요! 안 보이시면 '메시지 요청함' 확인해주세요💛
```
```
보내드렸어요📮 방산시장 가실 때 꺼내보세요!
```
```
DM 확인해주세요~ 궁금한 거 있으면 편하게 물어보세요🙂
```

### DM 첫 메시지 템플릿

```
안녕하세요! bbibbi_around예요🙂
댓글 남겨주셔서 감사해요.

요청하신 [자료 이름] 여기 있어요 👇
[노션 링크]

[한 줄 팁 — 예: 가기 전에 사고 싶은 제품 사진·모델명 캡처해 가세요!]
더 궁금한 거 있으면 이 DM으로 편하게 물어보세요💛
```

- 자료 안에 협찬 제품이 있으면 DM과 페이지 맨 위에 `#광고` 또는 `(협찬)` 표기.
- 가격 수치(○○원)는 넣지 않아요. 체감 표현("르그랑 기준 저렴하게 느껴졌어요")만 (12-13 사용자 요청).

### 자주 오는 질문 답 (빠른 답장으로 저장해 두기)

| 질문 | 답 (초안) |
|---|---|
| 링크가 안 열려요 | 인스타 안에서 안 열리면 링크 길게 눌러서 '브라우저로 열기' 해보세요! |
| DM이 안 왔어요 | '메시지 요청함'에 들어가 있을 수 있어요. 그래도 없으면 여기로 다시 보내드릴게요! |
| 가격이 얼마예요? | 가격은 시기·재고마다 달라서 가시기 전에 매장에 확인해보시는 게 정확해요! (근거 있는 품목만 구체 금액) |
| 세금 제 경우엔요? (②) | 개인 상황마다 달라서 제가 확답드리긴 어려워요🙏 위택스 계산기나 세무사 상담을 꼭 받아보세요! |

## 3. 자동 DM — 쓸 수 있는 방법만

| 방법 | 무엇 | 메모 |
|---|---|---|
| **수동 + 빠른 답장** (지금 바로) | 인스타 앱 → 설정 → 비즈니스/크리에이터 도구 → '빠른 답장'에 위 DM 템플릿 저장 → DM 창에서 단축어로 불러오기 | 비용 0, 댓글 적을 때 충분 |
| **ManyChat** (댓글 키워드 → 자동 DM) | Meta 공식 메시징 API를 쓰는 도구. 프로페셔널 계정 필요. ManyChat 앱/웹에서 사용자가 **인스타 공식 로그인 창**으로 직접 연결 | 무료 플랜 범위·연결 조건은 가입 시점 화면으로 확인 (바뀔 수 있음) |
| Meta Business Suite 자동화 | 메타 공식 앱의 자동 응답 기능 | 메뉴 이름·제공 기능은 계정마다 달라서 앱에서 직접 확인 필요 |

- **비밀번호를 달라는 도구·사람은 쓰지 않아요.** 연결은 항상 인스타/메타 공식 로그인 창에서 사용자가 직접.
- 비공식 자동화 앱(비밀번호 입력 방식, 팔로우/좋아요 자동화)은 계정 제한 위험이 있어 안 써요.
- 댓글에 대한 자동 DM은 메타 정책상 **댓글 단 사람에게 짧은 기간 안에 1회** 보내는 방식이라, 링크를 첫 메시지에 바로 넣는 게 좋아요.
- Posty 커넥터는 사용자 OAuth가 아직 안 돼 있어서 이 작업에 안 써요.

## 4. 공유자료 아이디어 3개 (지금 있는 콘텐츠로)

### ① 방산시장 르그랑 구매 가이드 — 키워드 `르그랑` (추천)
- **근거 콘텐츠:** `reels/bangsan/` 릴스 + 캡션(이미 "르그랑 댓글" CTA 있음) + `reels/bangsan/notion_draft.md`
- **형태:** 노션 공개 페이지 (노션 세션 초안을 그대로 리드마그넷으로 씀 → 일 중복 없음)
- **내용:** 에스피전기 위치·주소, 찾아가는 길 5단계(영상 캡처), "가기 전 준비물"(사고 싶은 제품 사진·모델명 캡처), 없는 제품 주문 팁
- **장점:** 캡션 CTA가 이미 있어 바로 연결됨. 오프라인 장소 정보라 저장·공유 동기가 큼
- **막힌 것:** 가격 비교 근거 없음 → 그 칸은 빼고 시작. 전화번호 게시 여부 확인. 노션 세션과 조율 필요

### ② 6월 1일 잔금일 체크리스트 (1장) — 키워드 `잔금`
- **근거 콘텐츠:** `drafts/instagram-0601-carousel.md` 6~7번 슬라이드
- **형태:** 노션 페이지 + 인쇄용 PDF 1장 (계약할 때 들고 가기)
- **내용:** 잔금일·등기 접수일 확인 칸, 특약 문구 예시 칸, 공시가격 조회(realtyprice.kr), 7·9월 재산세 / 12월 종부세 납부 달력, "세무 조언 아님·세무사 상담" 문구
- **장점:** 매년 5월에 다시 쓸 수 있는 시즌 자료
- **주의:** 캐러셀 금액 표는 **검증 안 됨 → 넣지 않음**. 특약 문구는 "예시"로만 표기하고 법률 문구처럼 단정하지 않기. 캐러셀이 아직 게시 전이라 공개 시점은 캐러셀과 같이

### ③ 집 계약 → 반셀프 인테리어 준비 타임라인 — 키워드 `셀인`
- **근거 콘텐츠:** ②의 계약·잔금 일정 + ①의 자재 구매처를 한 줄 타임라인으로 연결
- **형태:** 노션 페이지 (구간별 체크박스)
- **내용:** 계약(6/2 이후 잔금 특약) → 잔금·등기 → 공정 순서 → 자재 구매처(방산시장 르그랑) → 입주
- **장점:** 계정 방향(구축 아파트 반셀프 인테리어)과 가장 잘 맞고, 앞으로 콘텐츠가 늘 때마다 칸을 채워 키워갈 수 있음
- **막힌 것:** 공정 순서 부분은 사용자 실제 경험이 필요 (지금 저장소엔 공정 순서 콘텐츠가 없음)

## 5. 프로필 링크(link-in-bio) 연결

프로필 세션 결정: 링크는 **litt.ly 1개** (`profile/README.md`).

1. 공유자료 노션 페이지를 웹에 게시 → 링크 복사
2. litt.ly 앱/웹에서 버튼 추가 — 버튼 이름은 구체적으로: `방산시장 르그랑 구매 가이드`, `6월 1일 잔금일 체크리스트`
3. 릴스·캐러셀 캡션 CTA는 **댓글 키워드(DM)** 를 주로, "프로필 링크에도 있어요"를 보조로
4. 자료가 3개 이상 쌓이면 노션에 "자료 모음" 상위 페이지를 만들고 litt.ly 버튼 하나로 묶기

DM 링크와 litt.ly 링크를 **같은 노션 주소**로 쓰면 고칠 곳이 한 군데예요.

---

## 참고
- 요청받은 social-media-skills 플러그인 스킬(lead-magnets-and-funnels 등)은 이 세션 스킬 목록에 없어서 불러오지 못했어요. 이 문서는 저장소 규칙(HANDOFF.md)과 기존 콘텐츠 기준으로 작성했어요.
- 자동 DM 도구의 요금·연결 조건은 바뀔 수 있어서 금액·조건을 단정하지 않았어요. 연결할 때 화면에서 확인해요.
