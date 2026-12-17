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
