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
TEXT = os.environ.get("TEXT", "1") != "0"   # TEXT=0: video only (watermark kept), subtitles exported as a proposal
ZOOM = float(os.environ.get("ZOOM", "0"))
scenes = json.load(open(os.path.join(HERE, SCRIPT), encoding="utf-8"))

def clip(name, seconds, out):
    """Photos stay still (ZOOM=0, default) or push in slightly; videos (Live Photos) play as they are, 1x."""
    media_clip(name, seconds, out, False, zoom=ZOOM)


def timings(s):
    """Videos keep their own length; photos share the rest of the scene by weight."""
    T = float(s["secs"])
    vids = {m: dur(os.path.join(HERE, "media", m + ".mov")) for m in s["media"] if m.startswith("v")}
    w = s.get("weights", [1] * len(s["media"]))
    pw = sum(wi for m, wi in zip(s["media"], w) if not m.startswith("v"))
    rest = T - sum(vids.values())
    if rest < -0.05 or (pw == 0 and rest > 0.05):
        raise SystemExit(f"{s['id']}: secs {T} does not fit video lengths {vids}")
    return [vids[m] if m in vids else rest * wi / pw for m, wi in zip(s["media"], w)]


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


def plan_states(s):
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
        if b_ - a < 0.02:  # rounding sliver
            continue
        mid = (a + b_) / 2
        cap = next((t for x, y, t in s.get("caps", []) if x <= mid < y), None)
        key = next((k for k in keys if k.get("from", 0.0) <= mid < k.get("to", T)), None)
        out.append((a, b_, key, cap, s.get("hook", False)))
    return out


def main():
    jobs, plan = [], {}
    for s in scenes:
        plan[s["id"]] = plan_states(s)
        for k, (a, b_, key, cap, hook) in enumerate(plan[s["id"]]):
            name = f"v2_{s['id']}_{k}"
            open(os.path.join(B, name + ".html"), "w", encoding="utf-8").write(state_html(key, cap, hook) if TEXT else state_html(None, None, False))
            jobs.append(name)
    js = os.path.join(B, "shot.js")
    open(js, "w").write(b1.SHOT_JS)
    subprocess.run(["node", js] + jobs, check=True)

    outs = []
    for s in scenes:
        T = float(s["secs"])
        parts = []
        for i, (m, secs) in enumerate(zip(s["media"], timings(s))):
            p = os.path.join(B, f"v2_{s['id']}_m{i}.mp4")
            clip(m, secs, p)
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
    export_subtitles(final)


def export_subtitles(final):
    """Write the on-screen text as a timeline (subtitles.srt / subtitles.md) and a storyboard
    image with one frame per text state. The caption writer works from these files."""
    rows, t0 = [], 0.0
    for s in scenes:
        for a, b_, key, cap, _ in plan_states(s):
            rows.append((t0 + a, t0 + b_, s["id"], key["text"] if key else "", cap or ""))
        t0 += float(s["secs"])
    ts = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{round(x % 1 * 1000) % 1000:03d}"
    srt = "".join(f"{i}\n{ts(a)} --> {ts(b_)}\n{(k + chr(10)) if k else ''}{c}\n\n"
                  for i, (a, b_, _, k, c) in enumerate(rows, 1))
    open(os.path.join(HERE, "subtitles.srt"), "w", encoding="utf-8").write(srt)
    md = [f"# 영상 자막 타임라인 — {OUT}", "", f"전체 길이: {t0:.1f}초 · 무음(음악은 앱에서 추가) · " + ("자막 영상에 적용됨" if TEXT else "**자막 제안 — 아직 영상에 안 넣음** (TEXT=1로 빌드하면 들어가요)") + f" · 프레임 {len(rows)}컷은 storyboard.jpg 순서와 같아요", "",
          "| # | 시간 | 장면 | 큰 키워드 | 자막 |", "|---|---|---|---|---|"]
    md += [f"| {i} | {a:.1f}–{b_:.1f}s | {sid} | {k} | {c} |" for i, (a, b_, sid, k, c) in enumerate(rows, 1)]
    open(os.path.join(HERE, "subtitles.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    thumbs = []
    for i, (a, b_, *_r) in enumerate(rows):
        p = os.path.join(B, f"sb_{i:02d}.png")
        run(["ffmpeg", "-y", "-ss", f"{(a + b_) / 2:.3f}", "-i", final, "-frames:v", "1", "-vf", "scale=216:384", p])
        thumbs.append(p)
    from PIL import Image  # contact sheet, 6 per row, numbered like subtitles.md
    from PIL import ImageDraw
    cols, w, h = 6, 216, 384
    sheet = Image.new("RGB", (cols * w, -(-len(thumbs) // cols) * h), "black")
    for i, p in enumerate(thumbs):
        im = Image.open(p).convert("RGB")
        ImageDraw.Draw(im).text((8, 6), str(i + 1), fill="#ffe600")
        sheet.paste(im, (i % cols * w, i // cols * h))
    sheet.save(os.path.join(HERE, "storyboard.jpg"), quality=80)
    print("subtitles.srt, subtitles.md, storyboard.jpg written")


if __name__ == "__main__":
    main()
