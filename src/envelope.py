"""Kira amplitud audio per frame (30fps) untuk visual gelombang bunyi."""
import json, subprocess, sys
import numpy as np
wav, out = sys.argv[1:3]
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", wav, "-ac", "1", "-ar", "48000",
                                  "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
n = 48000 // 30
env = [float(np.sqrt(np.mean(a[i*n:(i+1)*n] ** 2))) if a[i*n:(i+1)*n].size else 0 for i in range(1350)]
m = max(env)
words = json.load(open("words.json"))
open(out, "w").write("window.ENV=" + json.dumps([round(e / m, 3) for e in env]) +
                     ";\nwindow.WORDS=" + json.dumps(words, ensure_ascii=False) + ";\n")
