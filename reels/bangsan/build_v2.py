"""No-narration reel in the account's own style: original-colour footage, hard cuts,
an outlined keyword plus one caption line in the upper third. Reuses media_clip() from build.py.

Run from reels/bangsan:  python3 -I build_v2.py   (SCRIPT=script_v2.json by default)
"""
import importlib.util, json, os, subprocess, html

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b1", os.path.join(HERE, "build.py"))
b1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b1)
W, H, FPS, B, run, dur, media_clip = b1.W, b1.H, b1.FPS, b1.B, b1.run, b1.dur, b1.media_clip

SCRIPT = os.environ.get("SCRIPT", "script_v2.json")
OUT = os.environ.get("OUT", "bangsan_v2.mp4")
scenes = json.load(open(os.path.join(HERE, SCRIPT), encoding="utf-8"))

def clip(name, seconds, out, blur):
    """Like media_clip, but a short video that runs out continues as a slow zoom on its last frame."""
    if name.startswith("v"):
        src = os.path.join(HERE, "media", name + ".mov")
        usable = dur(src) * 3.0  # media_clip slows video at most 3x
        if seconds > usable + 0.3:
            head, tail = os.path.join(B, f"{name}_head.mp4"), os.path.join(B, f"{name}_tail.mp4")
            media_clip(name, usable, head, blur)
            last = f"p{name}_last"  # media_clip reads build/<p...>.png
            run(["ffmpeg", "-y", "-sseof", "-0.1", "-i", src, "-frames:v", "1", "-vf",
                 "scale=1210:2150:force_original_aspect_ratio=increase,crop=1210:2150",
                 os.path.join(B, last + ".png")])
            media_clip(last, seconds - usable, tail, blur)
            lst = os.path.join(B, f"{name}_ht.txt")
            open(lst, "w").write(f"file '{head}'\nfile '{tail}'\n")
            run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
            return
    media_clip(name, seconds, out, blur)


def state_html(key, cap, hook):
    """Overlay in the account's own reel style (measured from its published reels):
    big outlined keyword in the upper third, one plain white caption line under it,
    small faint watermark low in the frame. No boxes, no blur, no cards."""
    e = html.escape
    parts = []
    if key:
        parts.append(f"<div class=key style='color:{key['color']};letter-spacing:{key.get('spacing', 0)}px'>{e(key['text'])}</div>")
    if cap:
        parts.append(f"<div class='cap{' hook' if hook else ''}'>{e(cap)}</div>")
    parts.append("<div class=wm>BBIBBI_AROUND</div>")
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:WM;src:url('../../fonts/Strenuous-Black.otf')}}
@font-face{{font-family:K;src:url('../../fonts/HSJiptokki-Black.ttf')}}
@font-face{{font-family:C;src:url('../../fonts/NanumSquareB.woff')}}
@font-face{{font-family:CE;src:url('../../fonts/NanumSquareEB.woff')}}
html,body{{margin:0;background:transparent}}
.card{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}
.key{{position:absolute;top:320px;left:0;width:{W}px;text-align:center;font-family:K;font-size:136px;line-height:1.1;
  -webkit-text-stroke:12px #000;paint-order:stroke fill;white-space:nowrap}}
.cap{{position:absolute;top:535px;left:90px;width:900px;text-align:center;font-family:C;font-size:50px;color:#fff;white-space:nowrap;
  -webkit-text-stroke:4px rgba(0,0,0,.6);paint-order:stroke fill;text-shadow:0 0 6px rgba(0,0,0,.6),0 1px 2px rgba(0,0,0,.8)}}
.cap.hook{{font-family:CE;font-size:70px;top:515px;-webkit-text-stroke:5px #4a4a4a;paint-order:stroke fill;text-shadow:none}}
.wm{{position:absolute;top:1430px;left:0;width:{W}px;text-align:center;font-family:WM;font-size:30px;color:rgba(255,255,255,.55);letter-spacing:1px}}
</style><div class=card>{''.join(parts)}</div><script>document.fonts.ready.then(()=>{{
for(const d of document.querySelectorAll('.cap')){{let f=parseFloat(getComputedStyle(d).fontSize);
  while(d.scrollWidth>900&&f>34){{f-=2;d.style.fontSize=f+'px'}}}}document.body.dataset.ready=1}})</script>"""


def states(s):
    """Cut the scene into intervals where the visible overlay stays the same."""
    T = float(s["secs"])
    keys = s.get("keys", [])
    marks = {0.0, T}
    for a, b_, _ in s.get("caps", []):
        marks |= {a, b_}
    for k in keys:
        marks |= {k.get("from", 0.0), k.get("to", T)}
    marks = sorted(m for m in marks if 0 <= m <= T)
    out = []
    for a, b_ in zip(marks, marks[1:]):
        mid = (a + b_) / 2
        cap = next((t for x, y, t in s.get("caps", []) if x <= mid < y), None)
        key = next((k for k in keys if k.get("from", 0.0) <= mid < k.get("to", T)), None)
        out.append((a, b_, key, cap, s.get("hook", False)))
    return out


def main():
    jobs, plan = [], {}
    for s in scenes:
        plan[s["id"]] = states(s)
        for k, (a, b_, key, cap, hook) in enumerate(plan[s["id"]]):
            name = f"v2_{s['id']}_{k}"
            open(os.path.join(B, name + ".html"), "w", encoding="utf-8").write(state_html(key, cap, hook))
            jobs.append(name)
    js = os.path.join(B, "shot.js")
    open(js, "w").write(b1.SHOT_JS)
    subprocess.run(["node", js] + jobs, check=True)

    outs = []
    for s in scenes:
        T = float(s["secs"])
        w = s.get("weights", [1] * len(s["media"]))
        parts = []
        for i, m in enumerate(s["media"]):
            p = os.path.join(B, f"v2_{s['id']}_m{i}.mp4")
            clip(m, T * w[i] / sum(w), p, s.get("blur", False))
            parts.append(p)
        lst = os.path.join(B, f"v2_{s['id']}_list.txt")
        open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        st = plan[s["id"]]
        cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst]
        for k in range(len(st)):
            cmd += ["-i", os.path.join(B, f"v2_{s['id']}_{k}.png")]
        cmd += ["-f", "lavfi", "-t", f"{T:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
        chain, last = [], "0:v"
        for k, (a, b_, *_rest) in enumerate(st):
            chain.append(f"[{last}][{k+1}:v]overlay=0:0:enable='between(t,{a:.3f},{b_ - 0.001:.3f})'[o{k}]")
            last = f"o{k}"
        out = os.path.join(B, f"v2_{s['id']}.mp4")
        cmd += ["-filter_complex", ";".join(chain) + f";[{last}]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]", "-map", "[v]",
                "-map", f"{len(st)+1}:a", "-t", f"{T:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                "-r", str(FPS), *b1.TAGS, "-c:a", "aac", "-b:a", "128k", out]
        run(cmd)
        outs.append(out)
        print(f"{s['id']}: {T:.1f}s, {len(st)} overlay states")
    lst = os.path.join(B, "v2_all.txt")
    open(lst, "w").write("".join(f"file '{o}'\n" for o in outs))
    final = os.path.join(B, OUT)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", final])
    print("total", round(dur(final), 2), "s ->", final)


if __name__ == "__main__":
    main()
