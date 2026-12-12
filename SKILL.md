---
name: satu_video_semua_platform
description: Ubah satu video (tautan online atau unggahan) menjadi versi semua platform sekaligus — Reels/TikTok/Shorts 9:16, Status WhatsApp 30 detik, feed 1:1, dan landscape 16:9 — dengan latar blur rapi tanpa potong subjek.
---

# Satu Video Semua Platform — Sekali Buat, Posting di Mana-mana

Pengguna mengirim satu video (tautan online atau unggahan); skill
menghasilkan empat versi siap posting sekaligus, masing-masing rasio dan
durasi pas untuk platformnya, dengan latar blur dari video itu sendiri
sehingga subjek tidak terpotong.

## Kapan dipakai

- Pengguna meminta versi TikTok/Shorts/Status/feed dari satu video.
- Pengguna berkata "jadikan semua platform", "versi status WA", "resize
  untuk TikTok", atau sejenisnya.

## Kebutuhan

- Python 3, ffmpeg (di PATH)
- yt-dlp untuk masukan tautan: `pip install yt-dlp`

## Langkah kerja

1. Terima masukan: tautan video online ATAU berkas unggahan.
2. Jalankan dari folder skill ini:

   ```
   python3 scripts/multi_platform.py <tautan-atau-berkas> --out hasil/
   ```

3. Hasil di folder keluaran:
   - `reels-tiktok-shorts-9x16.mp4` — 1080x1920 penuh
   - `status-whatsapp-9x16.mp4` — 1080x1920, 30 detik pertama
   - `feed-1x1.mp4` — 1080x1080 persegi
   - `landscape-16x9.mp4` — 1920x1080 mendatar
4. Verifikasi satu frame dari versi 9:16 dan 1:1: subjek utuh, latar
   blur rapi, tidak ada teks penting terpotong.
5. Kirim hasil: lampiran versi yang diminta + ZIP semua versi dengan
   link download beserta masa berlakunya bila banyak/besar.
