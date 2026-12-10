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
