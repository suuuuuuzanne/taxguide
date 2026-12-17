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
