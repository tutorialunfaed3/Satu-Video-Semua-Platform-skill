#!/usr/bin/env python3
"""Satu Video Semua Platform — satu video jadi versi semua platform.

Output di folder hasil:
  reels-tiktok-shorts-9x16.mp4  vertikal penuh
  status-whatsapp-9x16.mp4      vertikal, maks 30 detik pertama
  feed-1x1.mp4                  persegi untuk feed
  landscape-16x9.mp4            mendatar untuk YouTube/Facebook watch
Semua dengan latar blur dari video itu sendiri bila rasio berubah.

Contoh:
  multi_platform.py <url-atau-berkas> --out hasil/
"""
import argparse
import os
import subprocess
import sys


def run(cmd):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-3000:])
        raise SystemExit(f"Perintah gagal (exit {r.returncode}): {cmd[0]}")
    return r.stdout


def download(url, work_dir):
    try:
        import yt_dlp  # noqa: F401
    except ImportError:
        raise SystemExit("yt-dlp belum terpasang. Pasang dulu: pip install yt-dlp")
    os.makedirs(work_dir, exist_ok=True)
    out_tpl = os.path.join(work_dir, "source.%(ext)s")
    run([sys.executable, "-m", "yt_dlp", "--no-playlist",
         "-f", "bv*[height<=1080]+ba/b[height<=1080]/b",
         "--merge-output-format", "mp4", "-o", out_tpl, url])
    for name in sorted(os.listdir(work_dir)):
        if name.startswith("source."):
            return os.path.join(work_dir, name)
    raise SystemExit("Unduhan selesai tetapi berkas sumber tidak ditemukan.")


def render(src, dst, width, height, max_seconds=None):
    vf = (f"split[a][b];"
          f"[a]scale={width}:{height}:force_original_aspect_ratio=increase,"
          f"crop={width}:{height},boxblur=40:2[bg];"
          f"[b]scale={width}:{height}:force_original_aspect_ratio=decrease[fg];"
          f"[bg][fg]overlay=(W-w)/2:(H-h)/2")
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", src]
    if max_seconds:
        cmd += ["-t", str(max_seconds)]
    cmd += ["-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", dst]
    run(cmd)


def main():
    ap = argparse.ArgumentParser(description="Satu Video Semua Platform")
    ap.add_argument("input", help="Tautan video online atau berkas video lokal")
    ap.add_argument("--out", default="hasil-platform")
    args = ap.parse_args()

    out_dir = os.path.abspath(args.out)
    os.makedirs(out_dir, exist_ok=True)
    if args.input.startswith(("http://", "https://")):
        src = download(args.input, os.path.join(out_dir, "_sumber"))
    else:
        src = os.path.abspath(args.input)
        if not os.path.exists(src):
            raise SystemExit(f"Berkas tidak ditemukan: {src}")

    jobs = [
        ("reels-tiktok-shorts-9x16.mp4", 1080, 1920, None),
        ("status-whatsapp-9x16.mp4", 1080, 1920, 30),
        ("feed-1x1.mp4", 1080, 1080, None),
        ("landscape-16x9.mp4", 1920, 1080, None),
    ]
    for name, w, h, max_s in jobs:
        dst = os.path.join(out_dir, name)
        render(src, dst, w, h, max_s)
        print(f"OK {name} ({w}x{h})")
    print(f"Selesai: {len(jobs)} versi di {out_dir}")


if __name__ == "__main__":
    main()
