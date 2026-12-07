"""No-narration reel in the 'walking tour' style: clear footage, short timed captions,
a location card at the shop. Reuses media_clip() from build.py.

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

PIN = ("<svg viewBox='0 0 24 32' width='{w}' height='{h}'><path d='M12 0C5.4 0 0 5.2 0 11.7 0 20.4 12 32 12 32s12-11.6 "
       "12-20.3C24 5.2 18.6 0 12 0z' fill='#ef3b36'/><circle cx='12' cy='11.5' r='4.6' fill='#fff'/></svg>")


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


def state_html(title, cap, loc):
    e = html.escape
    parts = []
    if title:
        lines, chips, green = title
        if chips:  # account cover style: stepped black label chips above the headline
            parts.append("<div class=chips>" + "".join(f"<span>{e(x)}</span>" for x in chips) + "</div>")
        parts.append(f"<div class=h><div class='{'g' if green else ''}'>{e(lines[0])}</div><div>{e(lines[1])}</div></div>")
    if loc:
        parts.append(f"<div class=loc>{PIN.format(w=58, h=78)}<div class=bar></div><div>"
                     f"<div class=ln>{e(loc['name'])}</div><div class=la>{e(loc['addr'])}</div></div></div>")
    if cap:
        pin = PIN.format(w=26, h=35) if cap.endswith("@pin") else ""
        parts.append(f"<div class=cap><span>{e(cap.replace('@pin', ''))}{pin}</span></div>")
    parts.append("<div class=wm>BBIBBI_AROUND</div>")
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:WM;src:url('../../fonts/Strenuous-Black.otf')}}
@font-face{{font-family:C;src:url('../../fonts/NanumSquareEB.woff')}}
@font-face{{font-family:H;src:url('../../fonts/GmarketSansBold.woff')}}
@font-face{{font-family:M;src:url('../../fonts/GmarketSansMedium.woff')}}
html,body{{margin:0;background:transparent}}
.card{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}
.h{{position:absolute;top:560px;left:110px;width:860px;text-align:center;font-family:H;font-size:86px;line-height:1.3;color:#fff;
  -webkit-text-stroke:9px #000;paint-order:stroke fill;text-shadow:0 6px 18px rgba(0,0,0,.6)}}
.chips{{position:absolute;top:330px;height:187px;left:202px;width:678px;display:flex;flex-direction:column;justify-content:space-between;font-family:M;font-size:40px}}
.chips span{{background:#000;color:#fff;padding:6px 18px;width:max-content}}
.chips span:nth-child(2){{margin-left:150px;color:#b6f26b}} .chips span:nth-child(3){{margin-left:300px}}
.h .g{{color:#9cf25a}}
.cap{{position:absolute;top:922px;left:150px;width:780px;height:135px;display:flex;align-items:center;justify-content:center}}
.cap span{{font-family:C;font-size:50px;color:#fff;white-space:nowrap;display:inline-flex;align-items:center;gap:10px;
  text-shadow:0 0 6px rgba(0,0,0,.9),0 2px 3px rgba(0,0,0,.9),0 0 18px rgba(0,0,0,.6)}}
.loc{{position:absolute;top:740px;left:120px;display:flex;align-items:center;gap:18px}}
.loc svg{{filter:drop-shadow(0 3px 4px rgba(0,0,0,.5))}}
.bar{{width:5px;height:96px;background:#fff;box-shadow:0 0 6px rgba(0,0,0,.6)}}
.ln{{font-family:H;font-size:50px;color:#ffe14a;-webkit-text-stroke:6px #000;paint-order:stroke fill;text-shadow:0 2px 6px rgba(0,0,0,.6);white-space:nowrap}}
.la{{font-family:M;font-size:32px;color:#fff;margin-top:6px;text-shadow:0 0 6px rgba(0,0,0,.95),0 2px 3px #000;white-space:nowrap}}
.wm{{position:absolute;top:1300px;left:202px;width:678px;text-align:center;font-family:WM;font-size:40px;color:#fff;letter-spacing:2px;opacity:.9;
  text-shadow:0 0 8px rgba(0,0,0,.7)}}
</style><div class=card>{''.join(parts)}</div><script>document.fonts.ready.then(()=>document.body.dataset.ready=1)</script>"""


def states(s):
    """Cut the scene into intervals where the visible overlay stays the same."""
    T = float(s["secs"])
    marks = {0.0, T}
    for a, b_, _ in s.get("caps", []):
        marks |= {a, b_}
    if s.get("title"):
        marks.add(s.get("title_until", T))
    if s.get("loc"):
        marks.add(s["loc"].get("from", 0.0))
    marks = sorted(m for m in marks if 0 <= m <= T)
    out = []
    for a, b_ in zip(marks, marks[1:]):
        mid = (a + b_) / 2
        cap = next((t for x, y, t in s.get("caps", []) if x <= mid < y), None)
        title = ((s["title"], s.get("chips"), s.get("green", False))
                 if s.get("title") and mid < s.get("title_until", T) else None)
        loc = s.get("loc") if s.get("loc") and mid >= s["loc"].get("from", 0.0) else None
        out.append((a, b_, title, cap, loc))
    return out


def main():
    jobs, plan = [], {}
    for s in scenes:
        plan[s["id"]] = states(s)
        for k, (a, b_, title, cap, loc) in enumerate(plan[s["id"]]):
            name = f"v2_{s['id']}_{k}"
            open(os.path.join(B, name + ".html"), "w", encoding="utf-8").write(state_html(title, cap, loc))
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
        cmd += ["-filter_complex", ";".join(chain) + f";[{last}]format=yuv420p[v]", "-map", "[v]",
                "-map", f"{len(st)+1}:a", "-t", f"{T:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                "-r", str(FPS), "-c:a", "aac", "-b:a", "128k", out]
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
