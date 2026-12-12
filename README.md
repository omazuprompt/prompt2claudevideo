# prompt2claudevideo

`profil-huzairin-30s.mp4` — video menegak 1080x1920, 30 saat, 30fps, dibina daripada audio perkenalan (asal 44.5s).

## Cara ia dibina
1. Transkripsi audio dengan faster-whisper (Whisper small), dapat masa setiap perkataan.
2. `src/build_timeline.py` — potong 3 klip (buang 2 ayat), laju 1.07x, pad ke 30s, keluarkan `src/words.json`.
3. `src/envelope.py` — amplitud audio per frame untuk visual gelombang bunyi → `src/data.js`.
4. `src/video.html` — animasi deterministik `render(t)`: babak, selingan (wipe "BAB"), highlight & coretan istilah.
5. `src/render.js` — Playwright tangkap 900 frame, ffmpeg gabung dengan audio.

```bash
node src/render.js audio30.wav profil-huzairin-30s.mp4
```
