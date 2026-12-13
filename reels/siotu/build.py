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
        run(["ffmpeg", "-y", "-ss", str(c[1]), "-i", os.path.join(HERE, "media", c[0] + ".mov"), "-vf",
             "zscale=primariesin=smpte432:matrixin=170m:transferin=709:rangein=full:"
             "primaries=709:matrix=709:transfer=709:range=limited,format=yuv420p,"
             f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})*{c[3] if len(c) > 3 else 0.5},fps={FPS}",
             "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "14", *TAGS, out])
    return out, n / FPS


def cap_html(text, hook):
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:P7;src:url('../../fonts/Paperlogy-7Bold.woff2')}}
@font-face{{font-family:P8;src:url('../../fonts/Paperlogy-8ExtraBold.woff2')}}
html,body{{margin:0;background:transparent}}.card{{position:relative;width:{W}px;height:{H}px}}
.cap{{position:absolute;top:535px;left:90px;width:900px;text-align:center;font-family:P7;font-size:52px;color:#fff;white-space:nowrap;
-webkit-text-stroke:4px rgba(0,0,0,.6);paint-order:stroke fill;text-shadow:0 0 6px rgba(0,0,0,.6),0 1px 2px rgba(0,0,0,.8)}}
.cap.hook{{font-family:P8;font-size:68px;top:515px;-webkit-text-stroke:5px #4a4a4a}}
</style><div class=card><div class='cap{' hook' if hook else ''}'>{html.escape(text)}</div></div><script>document.fonts.ready.then(()=>{{
for(const d of document.querySelectorAll('.cap')){{let f=parseFloat(getComputedStyle(d).fontSize);
while(d.scrollWidth>900&&f>34){{f-=2;d.style.fontSize=f+'px'}}}}document.body.dataset.ready=1}})</script>"""


SHOT = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:%d,height:%d}});for(const id of process.argv.slice(2)){
await p.goto('file://%s/'+id+'.html');await p.waitForSelector('body[data-ready]');
await p.screenshot({path:'%s/'+id+'.png',omitBackground:true});}await b.close();})();""" % (W, H, B, B)


def main():
    files, starts, t = [], [], 0.0
    for i, c in enumerate(S["cuts"]):
        f, d = cut_clip(i, c); files.append(f); starts.append(t); t += d
    T = t
    lst = os.path.join(B, "list.txt")
    open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    clean = os.path.join(B, "siotu_clean.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo",
         "-t", f"{T:.3f}", "-c:v", "libx264", "-crf", "18", *TAGS, "-c:a", "aac", "-shortest", "-movflags", "+faststart", clean])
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
