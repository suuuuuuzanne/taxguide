# 작업 인계 노트 (bbibbi_around 인스타 작업)

> 이 파일 하나로 어디서든 이어서 작업할 수 있게 정리한 문서예요.
> 다른 세션·다른 도구(클로드 앱, 다른 AI, 사람)에 넘길 때 **이 파일을 그대로 주면 돼요.**
> 작업이 끝날 때마다 맨 아래 "진행 기록"과 "다음 할 일"을 갱신해요.

- 저장소: `suuuuuuzanne/taxguide`
- 작업 브랜치: `claude/instagram-agent-skill-connect-k6k3al`
- 마지막 갱신: 2026-12-07

---

## 1. 전체 그림

| 작업 | 상태 | 위치 |
|---|---|---|
| 세금 가이드 페이지 오류 수정 | ✅ 완료 | `index.html` |
| 6월 1일 과세기준일 캐러셀 + 캡션 초안 | ✅ 초안 완료 (금액 표는 재확인 필요) | `drafts/instagram-0601-carousel.md` |
| 릴스 템플릿 (인스타 안전영역) | ✅ 완료 | `reels/template/cover.html` (`?guide=1`로 안전영역 표시) |
| 방산시장 르그랑 릴스 (무음, 25.3초) | 🔄 자막 없는 영상본 완료 → 자막 제안 확인 대기 | `reels/bangsan/` |
| 방산시장 릴스 캡션 | ✅ 초안 완료 (확인 필요 6가지는 caption.md 하단) | `reels/bangsan/caption.md` |
| 인스타 스킬 연결 | Social Media Skills ✅ / Posty ⏸ OAuth 필요 | 아래 5번 |

## 2. 작업 방식 (정해진 규칙)

1. **영상 먼저, 캡션은 나중.** 영상 세션이 자막을 영상 길이에 맞춰 확정 → `subtitles.md` 생성 → 캡션 세션이 그걸 근거로 캡션 작성.
2. **캡션은 별도 세션**이 `.claude/skills/reel-caption/SKILL.md`(reel-caption 스킬)를 따라 써요.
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

## 4. 방산시장 릴스 (`reels/bangsan/`)

**주제 (12-07 변경):** 방산시장 삼원전기보다 저렴한 숨은 르그랑 판매처 — 에스피전기, 서울 중구 을지로33길 36 (방산시장), T. 2265-3933

### 파일

| 파일 | 설명 | git |
|---|---|---|
| `build_v2.py` | **현재 쓰는 빌드 스크립트** (계정 스타일, 무음) | ✅ |
| `script_v2.json` | 장면·자막·키워드 구성 (이것만 고치면 영상이 바뀜) | ✅ |
| `subtitles.md` / `.srt` | 빌드할 때 자동 생성되는 자막 타임라인 | ✅ |
| `storyboard.jpg` | 자막 한 줄당 한 컷, 번호 = subtitles.md 행 번호 | ✅ |
| `caption.md` | 캡션 (캡션 세션이 관리) | ✅ |
| `build.py` | 공용 함수 + 나레이션 버전 빌드 (`script.json`) | ✅ |
| `narration.md` | 녹음용 대본 (나레이션 버전, 현재 안 씀) | ✅ |
| `script_silent.json` | 예전 큰 제목 버전 (안 씀) | ✅ |
| `media/` | 원본 사진 9장(p0656~p0669.jpg), 라이브포토 5개(v0171, v0173, v0655, v0659, v0667.mov) | ❌ 용량·개인정보로 제외 |
| `build/` | 중간 파일, 결과 `build/bangsan_v2.mp4` | ❌ |

- 안 쓰는 소재: `p0669`(미래상사), `v0667`(선풍기 가게) — 다른 가게라 제외.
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
  - 사용자 제공: `Strenuous-Black.otf`, `HSJiptokki-Black.ttf` 외 여러 개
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

## 5. 도구·연결 상태

| 도구 | 상태 | 비고 |
|---|---|---|
| Social Media Skills 플러그인 | ✅ 설치됨 | 캡션·훅·릴스 대본 등 스킬 |
| Posty (예약 게시) | ⏸ | claude.ai 커넥터 설정에서 사용자가 OAuth 로그인해야 함 |
| reel-caption 스킬 | ✅ 저장소에 있음 | `.claude/skills/reel-caption/SKILL.md` |
| MeloTTS (무료 한국어 TTS) | 이전 세션 컨테이너에만 설치 (지금은 안 씀) | python 3.11 venv, unidic·NLTK 데이터·python-mecab-ko 필요 |
| 깃허브 앱 | ✅ 연결됨 | |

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

두 세션 모두 같은 브랜치에 푸시해요. 푸시 전에 `git fetch` + `merge`.

---

## 7. 다음 할 일

- [ ] 자막 제안(subtitles.md) 사용자 확인 → 수정 반영 후 `python3 -I build_v2.py`로 자막 넣기
- [ ] "삼원전기보다 저렴" 근거: 같은 제품 두 가게 가격(영수증·견적·사진) 확보. 실명 비교라 근거 필수
- [ ] 캡션 세션에 새 주제로 캡션 재작성 요청함 → 사용자가 직접 수정 예정

- [ ] 사용자 피드백: 라이브포토 원속도 버전(26.3초) 확인
- [ ] 라이브포토 전체 길이(비디오로 저장) 받으면 장면 다시 구성
- [ ] "최저가" 근거: 인터넷가 vs 매장가 실제 비교 금액 받기 → 장면·캡션 추가
- [ ] 영상 첫 자막 "숨은 최저가 판매처 아세요?"의 "최저가": 근거 생기면 유지, 아니면 "숨은 판매처"로 수정 (캡션은 이미 뺌)
- [ ] 캡션 확인 필요 사항: 협찬 여부, 댓글 DM 대응, 전화번호, 영업시간·휴무일
- [ ] 음악은 사용자가 인스타 앱에서 추가
- [ ] Posty OAuth (사용자)
- [ ] 6월 1일 캐러셀: 금액 표 위택스·세무사 확인 후 게시

## 8. 진행 기록 (최신이 위)

- **12-07** 주제를 "삼원전기보다 저렴한 숨은 르그랑 판매처"로 변경. 자막 없는 영상본(25.3초, 사진 고정, 라이브 원속도) 제작, 새 주제 자막 제안 작성, 캡션 세션에 재작성 요청

- **12-07** 캡션 세션이 subtitles.md 기준으로 캡션 작성 ("최저가" 빼고 "르그랑 숨은 판매처 아세요?"로 시작)
- **12-07** 계정 릴스 스타일로 재편집, 색보정 제거(P3 변환 오류 수정), 라이브포토 원속도로 변경, 자막·스토리보드 자동 내보내기 추가, 캡션 하위 세션 생성, 이 인계 문서 작성
- 이전: 무음 버전·워킹투어 버전·나레이션 버전 제작, MeloTTS 설치, 폰트 세팅, 안전영역 템플릿, 6월 1일 캐러셀 초안, `index.html` 날짜 오류 수정
