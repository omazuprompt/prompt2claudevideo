"""Potong audio asal (44.5s) jadi 30s dan hasilkan timeline perkataan dalam masa output."""
import json, sys, subprocess
SRC, TR, OUT_WAV, OUT_JSON = sys.argv[1:5]
SPEED = 1.07
CLIPS = [(0.00, 10.55), (16.35, 24.75), (31.55, 44.51)]   # (mula, tamat) dalam audio asal
FIX = {"elmu": "ilmu", "pempelajaran": "pembelajaran"}

segs = json.load(open(TR))
words, off = [], 0.0
for a, b in CLIPS:
    for s in segs:
        for w in s["words"]:
            if a <= w["s"] < b:
                txt = w["w"].strip()
                core = txt.strip(".,")
                if core.lower() in FIX:
                    txt = txt.replace(core, FIX[core.lower()])
                words.append({"w": txt, "s": round((w["s"] - a) / SPEED + off, 3),
                              "e": round((min(w["e"], b) - a) / SPEED + off, 3)})
    off += (b - a) / SPEED
print("audio output", round(off, 2), "s")

# audio: trim tiap klip + fade pendek di sambungan, concat, atempo, pad ke 30s
f = []
for i, (a, b) in enumerate(CLIPS):
    f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.04}:d=0.04[c{i}]")
f.append("".join(f"[c{i}]" for i in range(len(CLIPS))) + f"concat=n={len(CLIPS)}:v=0:a=1,atempo={SPEED},apad=whole_dur=30[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", SRC, "-filter_complex", ";".join(f),
                "-map", "[o]", "-ar", "48000", "-t", "30", OUT_WAV], check=True)
json.dump(words, open(OUT_JSON, "w"), ensure_ascii=False, indent=0)
for i, w in enumerate(words):
    print(i, w["w"], w["s"], w["e"])
