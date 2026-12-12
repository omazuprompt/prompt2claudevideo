# prompt2claudevideo

`profil-huzairin-45s.mp4` — video menegak 1080x1920, 45 saat, 30fps, guna audio perkenalan penuh (44.5s, tiada potongan). Versi 30s ada dalam git history.

## Cara ia dibina
1. Transkripsi audio dengan faster-whisper (Whisper small), dapat masa setiap perkataan.
2. `src/build_timeline.py` — guna audio penuh pada kelajuan asal, pad ke 45s, keluarkan `src/words.json`.
3. `src/envelope.py` — amplitud audio per frame untuk visual gelombang bunyi → `src/data.js`.
4. `src/video.html` — animasi deterministik `render(t)`: babak, selingan (wipe "BAB"), highlight & coretan istilah.
5. `src/render.js` — Playwright tangkap 1350 frame, ffmpeg gabung dengan audio.

```bash
node src/render.js audio45.wav profil-huzairin-45s.mp4
```
