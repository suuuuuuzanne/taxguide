"""Subtitles on top of the user's own edit (their Live Photo cut, their order); subtitle + voice only.

Run from reels/bangsan:  python3 -I build_user.py     (script_user.json)
Output: build/bangsan_user_sub.mp4 + subtitles_user.md. The video itself is not re-cut or colour-changed.
"""
import importlib.util, json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("v2", os.path.join(HERE, "build_v2.py"))
v2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v2)
B, run, TAGS = v2.B, v2.run, v2.b1.TAGS

S = json.load(open(os.path.join(HERE, "script_user.json"), encoding="utf-8"))


def cap_html(cap, hook):
    """Subtitle only (no keyword title, no watermark — the user adds those). Paperlogy font."""
    W, H = v2.W, v2.H
    body = f"<div class='cap{' hook' if hook else ''}'>{v2.html.escape(cap)}</div>" if cap else ""
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:P7;src:url('../../fonts/Paperlogy-7Bold.woff2')}}
@font-face{{font-family:P8;src:url('../../fonts/Paperlogy-8ExtraBold.woff2')}}
html,body{{margin:0;background:transparent}}
.card{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}
.cap{{position:absolute;top:535px;left:90px;width:900px;text-align:center;font-family:P7;font-size:52px;color:#fff;white-space:nowrap;
  -webkit-text-stroke:4px rgba(0,0,0,.6);paint-order:stroke fill;text-shadow:0 0 6px rgba(0,0,0,.6),0 1px 2px rgba(0,0,0,.8)}}
.cap.hook{{font-family:P8;font-size:68px;top:515px;-webkit-text-stroke:5px #4a4a4a}}
</style><div class=card>{body}</div><script>document.fonts.ready.then(()=>{{
for(const d of document.querySelectorAll('.cap')){{let f=parseFloat(getComputedStyle(d).fontSize);
  while(d.scrollWidth>900&&f>34){{f-=2;d.style.fontSize=f+'px'}}}}document.body.dataset.ready=1}})</script>"""


def main():
    T = float(S["secs"])
    scene = {"secs": T, "caps": S["caps"], "keys": S["keys"]}
    st = v2.plan_states(scene)
    names = []
    for k, (a, b_, key, cap, _) in enumerate(st):
        name = f"u_{k:02d}"
        hook = a < S.get("hook_until", 0)
        open(os.path.join(B, name + ".html"), "w", encoding="utf-8").write(cap_html(cap, hook))
        names.append(name)
    js = os.path.join(B, "shot.js"); open(js, "w").write(v2.b1.SHOT_JS)
    subprocess.run(["node", js] + names, check=True)
    cmd = ["ffmpeg", "-y", "-i", os.path.join(HERE, S["video"])]
    for n in names:
        cmd += ["-i", os.path.join(B, n + ".png")]
    chain, last = ["[0:v]scale=in_range=pc:out_range=tv:in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p[b]"], "b"
    for k, (a, b_, *_r) in enumerate(st):
        chain.append(f"[{last}][{k+1}:v]overlay=0:0:enable='between(t,{a:.3f},{b_ - 0.001:.3f})'[o{k}]"); last = f"o{k}"
    out = os.path.join(B, "bangsan_user_sub.mp4")
    V = S.get("voice")
    if V:  # place each narration line at its own time, original video sound kept quietly underneath
        cmd += ["-i", os.path.join(HERE, V["file"])]
        vi = len(names) + 1
        if V.get("continuous"):  # whole recording as-is, no per-line cutting
            ms = int(round(V.get("offset", 0) * 1000))
            chain.append(f"[{vi}:a]adelay={ms}|{ms},apad=whole_dur={T:.3f},atrim=0:{T:.3f},asetpts=PTS-STARTPTS[aout]")
            V = dict(V, lines=[])
        p0, p1 = V.get("pad", [0, 0])
        parts = []
        for j, (a, b_, at) in enumerate(V["lines"]):
            ms = int(round((at - p0) * 1000))
            chain.append(f"[{vi}:a]atrim={a - p0:.3f}:{b_ + p1:.3f},asetpts=PTS-STARTPTS,adelay={ms}|{ms}[l{j}]")
            parts.append(f"[l{j}]")
        # original video sound is dropped entirely (the user lays BGM in later) — voice only, padded to full length
        if parts:
            chain.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{T:.3f}[sil]")
            chain.append("[sil]" + "".join(parts) + f"amix=inputs={len(parts) + 1}:normalize=0:duration=longest,atrim=0:{T:.3f},asetpts=PTS-STARTPTS[aout]")
        amap = "[aout]"
    else:
        amap = "0:a?"
    cmd += ["-filter_complex", ";".join(chain) + f";[{last}]format=yuv420p[v]", "-map", "[v]", "-map", amap,
            "-t", f"{T:.3f}", "-c:v", "libx264", "-crf", "18", "-preset", "medium", *TAGS, "-c:a", "aac", "-b:a", "160k",
            "-movflags", "+faststart", out]
    run(cmd)
    md = ["# 자막 체크 — 사용자 편집본 기준", "", f"영상: 사용자가 만든 라이브 편집본 {T:.1f}초 (컷·순서 그대로. 음성은 녹음 파일을 자르지 않고 0초부터 그대로, 자막은 음성 문장 타이밍. 원래 영상 소리 없음)", "",
          "| # | 시간 | 큰 키워드 | 자막 |", "|---|---|---|---|"]
    md += [f"| {i} | {a:.1f}–{b_:.1f}s | {key['text'] if key else ''} | {cap or ''} |" for i, (a, b_, key, cap, _) in enumerate(st, 1)]
    open(os.path.join(HERE, "subtitles_user.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print("->", out)


if __name__ == "__main__":
    main()
