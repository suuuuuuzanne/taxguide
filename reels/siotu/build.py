"""시오튜 릴스: 사진·영상을 원색·원속도로 이어 붙이고 Paperlogy 자막만 얹음 (방산 최종본과 같은 스타일).

Run from reels/siotu:  python3 -I build.py
Output: build/siotu_clean.mp4 (자막 없음), build/siotu_sub.mp4 (자막), subtitles.md
"""
import json, os, subprocess, html
from PIL import Image, ImageOps, ImageCms

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "build"); os.makedirs(B, exist_ok=True)
W, H, FPS = 1080, 1920, 30
TAGS = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
S = json.load(open(os.path.join(HERE, "script.json"), encoding="utf-8"))
run = lambda c: subprocess.run(c, check=True, capture_output=True)
SRGB = ImageCms.createProfile("sRGB")


def photo_png(name):
    """EXIF 회전, Display P3 -> sRGB(색보정 아님, 색공간 변환), 가운데 9:16 크롭."""
    out = os.path.join(B, name + ".png")
    if os.path.exists(out):
        return out
    im = Image.open(os.path.join(HERE, "media", name + ".jpg"))
    icc = im.info.get("icc_profile")
    im = ImageOps.exif_transpose(im).convert("RGB")
    if icc:
        import io
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), SRGB, outputMode="RGB")
    w, h = im.size
    cw = min(w, round(h * 9 / 16)); ch = round(cw * 16 / 9)
    x, y = (w - cw) // 2, (h - ch) // 2
    im.crop((x, y, x + cw, y + ch)).resize((W, H), Image.LANCZOS).save(out)
    return out


def cut_clip(i, c):
    out = os.path.join(B, f"c{i:02d}.mp4")
    if len(c) == 2:
        n = round(c[1] * FPS)
        run(["ffmpeg", "-y", "-loop", "1", "-i", photo_png(c[0]), "-vf",
             f"scale={W}:{H},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,fps={FPS}",
             "-frames:v", str(n), "-c:v", "libx264", "-crf", "14", *TAGS, out])
    else:
        n = round((c[2] - c[1]) * FPS)
        z = c[4] if len(c) > 4 else 1.0  # 5번째 값: 확대 배율 (가장자리 검은 띠 잘라낼 때)
        src = os.path.join(HERE, "media", ("live_all" if c[0] == "L" else c[0]) + ".mov")
        # 'L' = 사용자가 라이브포토를 이어 붙인 합본(이미 bt709 full range) -> 범위만 변환. 아이폰 원본 영상은 P3 -> 709.
        conv = ("scale=in_range=pc:out_range=tv:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p," if c[0] == "L" else
                "zscale=primariesin=smpte432:matrixin=170m:transferin=709:rangein=full:"
                "primaries=709:matrix=709:transfer=709:range=limited,format=yuv420p,")
        run(["ffmpeg", "-y", "-ss", str(c[1]), "-i", src, "-vf", conv +
             f"scale={round(W*z)}:{round(H*z)}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})*{c[3] if len(c) > 3 else 0.5}:(ih-{H})/2,fps={FPS}",
             "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "14", *TAGS, out])
    return out, n / FPS


def dup_frames(path, thr=0.3):
    """같은 그림이 이어지는 프레임 번호 (108x192 흑백 평균차 < thr). 사진 컷은 제외하고 쓸 것."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", "scale=108:192,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 192, 108).astype(np.int16)
    d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
    return [i + 1 for i, x in enumerate(d) if x < thr]


def smooth(src, out, keep):
    """렉 제거: 영상 컷 안의 반복 프레임을 빼고 움직임 보간(원속도 유지), 남는 컷 끝 멈춤은 삭제."""
    drop = [n for n in dup_frames(src) if not keep(n)]
    if not drop:
        return src
    tmp = out + ".mi.mp4"
    sel = "select='not(" + "+".join(f"eq(n\\,{n})" for n in drop) + ")'"
    run(["ffmpeg", "-y", "-i", src, "-vf", sel + ",minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=fdiff:scd_threshold=8,format=yuv420p",
         "-an", "-c:v", "libx264", "-crf", "14", *TAGS, tmp])
    drop2 = [n for n in dup_frames(tmp) if not keep(n)]
    sel2 = ("select='not(" + "+".join(f"eq(n\\,{n})" for n in drop2) + ")'," if drop2 else "") + "setpts=N/30/TB"
    run(["ffmpeg", "-y", "-i", tmp, "-vf", sel2 + ",format=yuv420p", "-r", "30", "-an", "-c:v", "libx264", "-crf", "14", *TAGS, out])
    return out


FONT = "Ajaseu-Bold.ttf"  # 12-16 사용자 선택 (이전: Paperlogy-7Bold/8ExtraBold)


PALETTE = json.load(open(os.path.join(HERE, "..", "template", "caption_colors.json"), encoding="utf-8"))["palettes"]


def cap_html(text, hook):
    p = next(x for x in PALETTE if x["id"] == S.get("palette", 5))
    color = p["point"] if hook else p["base"]
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:CAP;src:url('../../fonts/{FONT}')}}
html,body{{margin:0;background:transparent}}.card{{position:relative;width:{W}px;height:{H}px}}
.cap{{position:absolute;top:530px;left:90px;width:900px;text-align:center;font-family:CAP;font-size:{70 if hook else 60}px;color:{color};white-space:nowrap;
letter-spacing:1px;-webkit-text-stroke:{7 if hook else 6}px {p['stroke']};paint-order:stroke fill;text-shadow:0 0 6px {p['stroke']}80}}
</style><div class=card><div class=cap>{html.escape(text)}</div></div><script>document.fonts.load('60px CAP').then(()=>{{
if(!document.fonts.check('60px CAP'))throw new Error('font missing');
for(const d of document.querySelectorAll('.cap')){{let f=parseFloat(getComputedStyle(d).fontSize);
while(d.scrollWidth>900&&f>34){{f-=2;d.style.fontSize=f+'px'}}}}document.body.dataset.ready=1}})</script>"""


def crop_png(path):
    """글자 영역만 잘라서 (이미지, x, y). 애니메이션은 작은 영역에서 처리."""
    from PIL import Image
    im = Image.open(path); x0, y0, x1, y1 = im.getbbox()
    x0, y0 = max(0, x0 - 4), max(0, y0 - 4)
    out = path.replace(".png", "_c.png"); im.crop((x0, y0, min(W, x1 + 4), min(H, y1 + 4))).save(out)
    return out, x0, y0


ANIMS = ["type", "fade_up", "slide", "fade_up", "type", "slide"]


def anim_filters(k, idx, a, b_, x, y, base_label):
    """자막 애니메이션: type(왼쪽부터 타이핑처럼 드러남) / fade_up(페이드+살짝 위로) / slide(왼쪽에서 밀려 들어옴). 끝날 때는 0.15초 페이드아웃."""
    kind = S.get("caption_anim") or ANIMS[k % len(ANIMS)]
    d_in, d_out = 0.35, 0.15
    pre = f"[{idx}:v]format=rgba,"
    if kind == "type":
        d_in = min(0.9, max(0.5, (b_ - a) * 0.35))
        pre += f"geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lt(X,W*clip((T-{a:.3f})/{d_in:.3f},0,1)),alpha(X,Y),0)',"
        xy = (f"{x}", f"{y}")
    elif kind == "slide":
        xy = (f"'{x}-140*max(0,1-(t-{a:.3f})/{d_in})^2'", f"{y}")
        pre += f"fade=t=in:st={a:.3f}:d={d_in}:alpha=1,"
    else:
        xy = (f"{x}", f"'{y}+36*max(0,1-(t-{a:.3f})/{d_in})^2'")
        pre += f"fade=t=in:st={a:.3f}:d={d_in}:alpha=1,"
    pre += f"fade=t=out:st={b_ - d_out:.3f}:d={d_out}:alpha=1[c{k}]"
    ov = f"[{base_label}][c{k}]overlay=x={xy[0]}:y={xy[1]}:eval=frame:enable='between(t,{a:.3f},{b_ - 0.001:.3f})'[o{k}]"
    return [pre, ov], kind


SHOT = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:%d,height:%d}});for(const id of process.argv.slice(2)){
await p.goto('file://%s/'+id+'.html');await p.waitForSelector('body[data-ready]');
await p.screenshot({path:'%s/'+id+'.png',omitBackground:true});}await b.close();})();""" % (W, H, B, B)


def place_voice(V, starts):
    """각 문장을 목표 컷 시작에 맞추되 앞 문장과 G초 넘게 벌어지면 당김 (방산과 같은 규칙). lead초 앞은 비움."""
    G, pe, out = V.get("max_gap", 1.0), None, []
    for ln in V["lines"]:
        t = max(V.get("lead", 1.5), starts[ln["cut"]] + ln.get("off", 0)) if pe is not None else V.get("lead", 1.5)
        s_ = t if pe is None else min(max(t, pe + 0.15), pe + G)
        out.append((s_, ln)); pe = s_ + ln["src"][1] - ln["src"][0]
    return out


def voice_and_subs(T, starts, clean):
    V = S["voice"]; placed = place_voice(V, starts)
    p0, p1 = V.get("pad", [0.05, 0.08])
    names, spans = [], []
    for k, (at, ln) in enumerate(placed):
        end = placed[k + 1][0] if k + 1 < len(placed) else min(T, at + ln["src"][1] - ln["src"][0] + 0.8)
        spans.append((at, end, ln["text"]))
        open(os.path.join(B, f"s_{k:02d}.html"), "w", encoding="utf-8").write(cap_html(ln["text"], k == 0)); names.append(f"s_{k:02d}")
    js = os.path.join(B, "shot.js"); open(js, "w").write(SHOT)
    subprocess.run(["node", js] + names, check=True)
    crops = [crop_png(os.path.join(B, n + ".png")) for n in names]
    cmd = ["ffmpeg", "-y", "-i", clean] + sum([["-loop", "1", "-framerate", str(FPS), "-t", f"{T:.3f}", "-i", c[0]] for c in crops], []) + ["-i", os.path.join(HERE, V["file"])]
    vi = len(names) + 1
    chain, last, kinds = [], "0:v", []
    for k, ((a, b_, _), (_, x, y)) in enumerate(zip(spans, crops)):
        f, kind = anim_filters(k, k + 1, a, b_, x, y, last); chain += f; last = f"o{k}"; kinds.append(kind)
    parts = []
    for j, (at, ln) in enumerate(placed):
        a, b_ = ln["src"]; ms = int(round((at - p0) * 1000))
        chain.append(f"[{vi}:a]atrim={a - p0:.3f}:{b_ + p1:.3f},asetpts=PTS-STARTPTS,adelay={ms}|{ms}[l{j}]"); parts.append(f"[l{j}]")
    chain.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{T:.3f}[sil]")
    chain.append("[sil]" + "".join(parts) + f"amix=inputs={len(parts)+1}:normalize=0:duration=longest,atrim=0:{T:.3f},asetpts=PTS-STARTPTS[aout]")
    out = os.path.join(B, "siotu_voice.mp4")
    run(cmd + ["-filter_complex", ";".join(chain), "-map", f"[{last}]", "-map", "[aout]", "-t", f"{T:.3f}", "-c:v", "libx264", "-crf", "18",
               *TAGS, "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out])
    md = ["# 시오튜 릴스 — 자막(음성 배치 결과)", "", f"영상 {T:.1f}초 · 앞 {V.get('lead', 1.5)}초 비움(제목 자리) · Paperlogy 자막 · 원래 소리 없음(BGM은 사용자)", "",
          "| # | 시간 | 자막 | 애니메이션 |", "|---|---|---|---|"] + [f"| {k+1} | {a:.1f}–{b_:.1f}s | {txt} | {kinds[k]} |" for k, (a, b_, txt) in enumerate(spans)]
    open(os.path.join(HERE, "subtitles.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(f"-> {out}")


def main():
    clean = os.path.join(B, "siotu_clean.mp4")
    if os.environ.get("REUSE") and os.path.exists(clean):  # 컷·렉 제거는 그대로 두고 음성·자막만 다시
        cs = json.load(open(os.path.join(B, "cuts.json")))
        T = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", clean],
                                 capture_output=True, text=True).stdout)
        return voice_and_subs(T, [a for _, a in cs], clean)
    files, starts, t = [], [], 0.0
    for i, c in enumerate(S["cuts"]):
        f, d = cut_clip(i, c); files.append(f); starts.append(t); t += d
    lst = os.path.join(B, "list.txt")
    open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    joined = os.path.join(B, "joined.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])
    photo = [(round(a * FPS), round((a + (c[1] if len(c) == 2 else 0)) * FPS)) for c, a in zip(S["cuts"], starts) if len(c) == 2]
    sm = smooth(joined, os.path.join(B, "smooth.mp4"), lambda n: any(a <= n < b for a, b in photo))
    if sm != joined:  # 잘린 프레임만큼 컷 시작 시각 다시 계산
        drop_t = len(starts)
        T_new = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sm],
                                     capture_output=True, text=True).stdout)
        print(f"렉 제거: {t:.2f}s -> {T_new:.2f}s")
        t = T_new
    T = t
    open(lst, "w").write(f"file '{sm}'\n")
    clean = os.path.join(B, "siotu_clean.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo",
         "-t", f"{T:.3f}", "-c:v", "libx264", "-crf", "18", *TAGS, "-c:a", "aac", "-shortest", "-movflags", "+faststart", clean])
    open(os.path.join(B, "cuts.json"), "w").write(json.dumps([[c[0], round(a, 2)] for c, a in zip(S["cuts"], starts)]))
    if S.get("voice"):
        open(os.path.join(B, "cuts.json"), "w").write(json.dumps([[c[0], round(a * T / max(t, 1e-6), 2)] for c, a in zip(S["cuts"], starts)]))
        return voice_and_subs(T, [a for _, a in json.load(open(os.path.join(B, "cuts.json")))], clean)
    if not S["caps"]:
        print(f"-> {clean} ({T:.2f}s, 자막 없음)"); return
    caps = [(starts[ci] + off, txt) for ci, off, txt in S["caps"]]
    spans = [(a, caps[k + 1][0] if k + 1 < len(caps) else T, txt) for k, (a, txt) in enumerate(caps)]
    names = []
    for k, (a, b_, txt) in enumerate(spans):
        open(os.path.join(B, f"s_{k:02d}.html"), "w", encoding="utf-8").write(cap_html(txt, k == 0)); names.append(f"s_{k:02d}")
    js = os.path.join(B, "shot.js"); open(js, "w").write(SHOT)
    subprocess.run(["node", js] + names, check=True)
    cmd = ["ffmpeg", "-y", "-i", clean] + sum([["-i", os.path.join(B, n + ".png")] for n in names], [])
    chain, last = [], "0:v"
    for k, (a, b_, _) in enumerate(spans):
        chain.append(f"[{last}][{k+1}:v]overlay=0:0:enable='between(t,{a:.3f},{b_-0.001:.3f})'[o{k}]"); last = f"o{k}"
    sub = os.path.join(B, "siotu_sub.mp4")
    run(cmd + ["-filter_complex", ";".join(chain), "-map", f"[{last}]", "-map", "0:a", "-c:v", "libx264", "-crf", "18",
               *TAGS, "-c:a", "copy", "-movflags", "+faststart", sub])
    md = ["# 시오튜 릴스 — 자막(=나레이션) 제안", "", f"영상 {T:.1f}초 · 컷 {len(files)}개 · 원색·원속도 · 첫 자막 1.5초부터(앞은 제목 자리)", "",
          "| # | 시간 | 자막 | 컷 |", "|---|---|---|---|"]
    for k, (a, b_, txt) in enumerate(spans):
        cs = [S["cuts"][i][0] for i in range(len(starts)) if starts[i] < b_ - 0.01 and (starts[i + 1] if i + 1 < len(starts) else T) > a + 0.01]
        md.append(f"| {k+1} | {a:.1f}–{b_:.1f}s | {txt} | {', '.join(cs)} |")
    md += ["", "## 녹음용 (CapCut TTS 1.4~1.7배속, 한 줄씩)", ""] + [f"{k+1}. {txt}" for k, (_, _, txt) in enumerate(spans)]
    open(os.path.join(HERE, "subtitles.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(f"-> {sub} ({T:.2f}s)")


if __name__ == "__main__":
    main()
