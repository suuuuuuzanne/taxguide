"""Build the 방산시장 reel: per-scene background + text overlay + narration, then concat.

Run from reels/bangsan:  python3 -I build.py
Needs: build/<scene>.wav (narration), build/p*.png (normalized photos), media/v*.mov,
       ../fonts (not in git), node + playwright for text overlays.
Layout follows ../template/cover.html (Instagram 9:16 safe zones).
"""
import json, os, subprocess, html, sys

W, H, FPS = 1080, 1920, 30
TAGS = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
PAD = 0.35  # silence after each narration line
HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "build")
SCRIPT = os.environ.get("SCRIPT", "script.json")  # e.g. SCRIPT=script_silent.json
OUT = os.environ.get("OUT", "bangsan_reel.mp4")
scenes = json.load(open(os.path.join(HERE, SCRIPT), encoding="utf-8"))

COVER = {  # chips + two-line headline, per scene that wants one
    "s1": (["반셀프", "르그랑 스위치", "사실 분들"], "르그랑 숨은 최저가", "판매처 공개"),
    "s6": (None, "'르그랑'", "댓글 남겨주세요"),
}


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True).stdout
    return float(out.strip())


def overlay_html(s):
    e = html.escape
    parts = []
    c = (s.get("chips"), *s["title"]) if "title" in s else COVER.get(s["id"])
    if c:
        chips, g, w = c
        if chips:
            parts.append("<div class=chips>" + "".join(f"<span>{e(x)}</span>" for x in chips) + "</div>")
        gcls = "g" if s.get("green", True) else ""
        parts.append(f"<div class=h><div class='{gcls}'>{e(g)}</div><div>{e(w)}</div></div>")
    if not s.get("cover"):
        for i, line in enumerate(s.get("sub", [])[:2]):
            parts.append(f"<div class='sub sub{i+1}'><span>{e(line)}</span></div>")
    parts.append("<div class=wm>BBIBBI_AROUND</div>")
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:WM;src:url('../../fonts/Strenuous-Black.otf')}}
@font-face{{font-family:Lb;src:url('../../fonts/GmarketSansMedium.woff')}}
@font-face{{font-family:H;src:url('../../fonts/GmarketSansBold.woff')}}
html,body{{margin:0;background:transparent}}
.card{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}
.chips{{position:absolute;top:245px;height:187px;left:202px;width:678px;display:flex;flex-direction:column;justify-content:space-between;font-family:Lb;font-size:40px}}
.chips span{{background:#000;color:#fff;padding:6px 18px;width:max-content}}
.chips span:nth-child(2){{margin-left:150px;color:#b6f26b}} .chips span:nth-child(3){{margin-left:300px}}
.h{{position:absolute;top:450px;height:373px;left:110px;width:860px;display:flex;flex-direction:column;justify-content:center;text-align:center;
  font-family:H;font-size:88px;line-height:1.3;color:#fff;-webkit-text-stroke:9px #000;paint-order:stroke fill;text-shadow:0 6px 18px rgba(0,0,0,.7)}}
.h .g{{color:#9cf25a}}
.sub{{position:absolute;left:202px;width:678px;height:135px;display:flex;align-items:center;justify-content:center;text-align:center;
  font-family:H;font-size:54px;color:#fff;-webkit-text-stroke:7px #000;paint-order:stroke fill;text-shadow:0 3px 10px rgba(0,0,0,.85);white-space:nowrap}}
.sub1{{top:922px}} .sub2{{top:1073px}}
.wm{{position:absolute;top:1300px;left:202px;width:678px;text-align:center;font-family:WM;font-size:40px;color:#fff;letter-spacing:2px;opacity:.9}}
</style><div class=card>{''.join(parts)}</div>
<script>
// shrink any subtitle line until it fits its 678px zone
document.fonts.ready.then(()=>{{for(const d of document.querySelectorAll('.sub')){{const s=d.querySelector('span');let f=54;
  while(s.getBoundingClientRect().width>660&&f>30){{f-=2;d.style.fontSize=f+'px'}}}}document.body.dataset.ready=1}});
</script>"""


SHOT_JS = """const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d}});
for(const id of process.argv.slice(2)){await p.goto('file://%s/'+id+'.html');
await p.waitForSelector('body[data-ready]');await p.screenshot({path:'%s/'+id+'.png',omitBackground:true});}
await b.close();})();""" % (W, H, B, B)


def render_overlays():
    for s in scenes:
        open(os.path.join(B, f"ov_{s['id']}.html"), "w", encoding="utf-8").write(overlay_html(s))
    js = os.path.join(B, "shot.js")
    open(js, "w").write(SHOT_JS)
    subprocess.run(["node", js] + [f"ov_{s['id']}" for s in scenes], check=True)


def trimmed_voice(sid):
    src, out = os.path.join(B, f"{sid}.wav"), os.path.join(B, f"{sid}_t.wav")
    trim = "silenceremove=start_periods=1:start_threshold=-45dB"
    run(["ffmpeg", "-y", "-i", src, "-af",
         f"{trim},areverse,{trim},areverse,aresample=48000", "-ac", "2", out])
    return out


def media_clip(name, seconds, out, blur, zoom=0.06):
    look = ",boxblur=14:2,eq=brightness=-0.22" if blur else ""
    frames = max(1, round(seconds * FPS))
    if name.startswith("p"):
        src = os.path.join(B, name + ".png")
        vf = (f"zoompan=z='1+{zoom}*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
              f":d={frames}:s={W}x{H}:fps={FPS}{look},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p")
        run(["ffmpeg", "-y", "-loop", "1", "-i", src, "-vf", vf, "-frames:v", str(frames), "-an", out])
    else:
        src = os.path.join(HERE, "media", name + ".mov")
        slow = min(3.0, max(1.0, seconds / dur(src)))
        vf = ("zscale=primariesin=smpte432:matrixin=170m:transferin=709:rangein=full:"
              "primaries=709:matrix=709:transfer=709:range=limited,format=yuv420p,"
              f"setpts={slow:.3f}*PTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              f"fps={FPS},tpad=stop_mode=clone:stop_duration={seconds:.2f}{look},format=yuv420p")
        run(["ffmpeg", "-y", "-i", src, "-vf", vf, "-frames:v", str(frames), "-an", out])


def silence(sid, seconds):
    out = os.path.join(B, f"{sid}_silent.wav")
    run(["ffmpeg", "-y", "-f", "lavfi", "-t", f"{seconds:.3f}", "-i", "anullsrc=r=48000:cl=stereo", out])
    return out


def build_scene(s):
    if "secs" in s:  # no narration: fixed length, silent track (music is added in the Instagram app)
        total = float(s["secs"])
        voice = silence(s["id"], total)
    else:
        voice = trimmed_voice(s["id"])
        total = dur(voice) + PAD
    n = len(s["media"])
    weights = s.get("weights", [1] * n)
    blur = s.get("blur", bool(s.get("cover") or s.get("end")))
    parts = []
    for i, m in enumerate(s["media"]):
        p = os.path.join(B, f"{s['id']}_{i}.mp4")
        media_clip(m, total * weights[i] / sum(weights), p, blur)
        parts.append(p)
    lst = os.path.join(B, f"{s['id']}_list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    out = os.path.join(B, f"{s['id']}.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-i", os.path.join(B, f"ov_{s['id']}.png"), "-i", voice,
         "-filter_complex", f"[0:v][1:v]overlay=0:0,format=yuv420p[v];[2:a]apad=whole_dur={total:.3f}[a]",
         "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", str(FPS), *TAGS,
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", out])
    return out, total


def split_recording(path):
    """Split one narration recording into per-scene build/<id>.wav at its longest pauses.

    The reader leaves ~1 s of silence between scene lines; we take the N-1 longest
    silences (N = scene count) as the cut points, in time order.
    """
    log = subprocess.run(["ffmpeg", "-i", path, "-af", "silencedetect=noise=-38dB:d=0.45",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    starts = [float(x.split("silence_start: ")[1].split()[0]) for x in log.splitlines() if "silence_start" in x]
    ends = [float(x.split("silence_end: ")[1].split()[0]) for x in log.splitlines() if "silence_end" in x]
    gaps = [(e - s, (s + e) / 2) for s, e in zip(starts, ends) if s > 0.3]
    need = len(scenes) - 1
    if len(gaps) < need:
        raise SystemExit(f"found {len(gaps)} pauses, need {need}: leave ~1s silence between lines")
    cuts = sorted(m for _, m in sorted(gaps, reverse=True)[:need])
    bounds = [0.0] + cuts + [dur(path)]
    for s, a, b in zip(scenes, bounds, bounds[1:]):
        run(["ffmpeg", "-y", "-i", path, "-ss", f"{a:.3f}", "-to", f"{b:.3f}",
             "-ac", "1", "-ar", "44100", os.path.join(B, f"{s['id']}.wav")])
        print(f"{s['id']}: {a:.2f}-{b:.2f}s")


def main():
    if len(sys.argv) > 1:  # python3 -I build.py <one narration recording>
        split_recording(sys.argv[1])
    render_overlays()
    outs = []
    for s in scenes:
        o, t = build_scene(s)
        print(f"{s['id']}: {t:.2f}s")
        outs.append(o)
    lst = os.path.join(B, "all.txt")
    open(lst, "w").write("".join(f"file '{o}'\n" for o in outs))
    final = os.path.join(B, OUT)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
         "-movflags", "+faststart", final])
    print("total", round(dur(final), 2), "s ->", final)


if __name__ == "__main__":
    main()
