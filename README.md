# Satu Video Semua Platform — Skill Muse AI

Satu video jadi **empat versi siap posting** sekaligus:

- **Reels / TikTok / Shorts** — vertikal 9:16 (1080x1920)
- **Status WhatsApp** — vertikal 9:16, 30 detik pertama
- **Feed** — persegi 1:1 (1080x1080)
- **Landscape** — 16:9 (1920x1080) untuk YouTube/Facebook watch

Rasio berubah dengan latar blur dari video itu sendiri, jadi subjek tidak
pernah terpotong. Kirim tautan online atau unggah berkasnya.

## Cara pakai

Di Muse AI, cukup bilang:

> Muse, pasang skill Satu Video Semua Platform dari https://github.com/tutorialunfaed3/Satu-Video-Semua-Platform-skill

Setelah terpasang, kirim video dan bilang "jadikan semua platform".

## Manual (tanpa Muse)

Kebutuhan: Python 3, ffmpeg, `pip install yt-dlp` untuk masukan tautan.

```bash
python3 scripts/multi_platform.py <tautan-atau-berkas> --out hasil/
```

skill github by: abdmurad

Lisensi: MIT
