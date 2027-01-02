#!/usr/bin/env python3
"""
Add opening hook caption (0.0s -> ~2.05s) and smooth ending punch-in zoom
to Minho Mayhem Reels episodes (1080x1920, 30fps) while preserving audio.
"""
import argparse, json, os, shutil, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_PATH = "/usr/share/fonts/truetype/sand-box/google/Gothic A1/GothicA1-Black.ttf"
SERIES_DIR = "/workspace/minho-series"
QA_DIR = "/workspace/minho-series/ops/hook_edit/qa"


def probe_video(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,duration",
        "-of", "json", path
    ]).decode()
    s = json.loads(out)["streams"][0]
    dur = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path
    ]).decode().strip())
    return int(s["width"]), int(s["height"]), dur


def render_hook_png(text, width, height, out_png, y_frac=0.22):
    """Render bold white Korean text with thick black outline + drop shadow onto transparent RGBA."""
    lines = [ln.strip() for ln in text.strip().split("\n") if ln.strip()]
    # Pick font size so widest line fits inside 84% of frame width (safe margins)
    max_w = int(width * 0.84)
    font_size = 78
    while font_size >= 44:
        font = ImageFont.truetype(FONT_PATH, font_size)
        dummy = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        widths = [dummy.textbbox((0, 0), ln, font=font, stroke_width=14)[2] for ln in lines]
        if max(widths) <= max_w:
            break
        font_size -= 4

    line_gap = int(font_size * 0.28)
    stroke_w = max(10, int(font_size * 0.18))

    # Measure total block height
    dummy = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    boxes = [dummy.textbbox((0, 0), ln, font=font, stroke_width=stroke_w) for ln in lines]
    line_heights = [b[3] - b[1] for b in boxes]
    total_h = sum(line_heights) + line_gap * (len(lines) - 1)

    # Shadow layer
    shadow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    y = int(height * y_frac) - total_h // 2
    for ln, b, lh in zip(lines, boxes, line_heights):
        tw = b[2] - b[0]
        x = (width - tw) // 2 - b[0]
        sd.text((x, y - b[1] + 8), ln, font=font, fill=(0, 0, 0, 190), stroke_width=stroke_w, stroke_fill=(0, 0, 0, 190))
        y += lh + line_gap
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=8))

    # Crisp foreground layer
    fg = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fg)
    y = int(height * y_frac) - total_h // 2
    for ln, b, lh in zip(lines, boxes, line_heights):
        tw = b[2] - b[0]
        x = (width - tw) // 2 - b[0]
        fd.text((x, y - b[1]), ln, font=font, fill=(255, 255, 255, 255), stroke_width=stroke_w, stroke_fill=(0, 0, 0, 255))
        y += lh + line_gap

    out = Image.alpha_composite(shadow, fg)
    out.save(out_png)


def build_contact_sheet(video_path, out_jpg, dur):
    """1 frame/sec contact sheet grid (5 columns)."""
    with tempfile.TemporaryDirectory() as td:
        subprocess.run([
            "ffmpeg", "-y", "-i", video_path,
            "-vf", "fps=1,scale=216:384",
            "-q:v", "4", f"{td}/f_%03d.jpg"
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        files = sorted(os.listdir(td))
        cols = 5
        rows = (len(files) + cols - 1) // cols
        w, h = 216, 384
        grid = Image.new("RGB", (w * cols, h * rows), (18, 18, 18))
        for idx, fn in enumerate(files):
            im = Image.open(os.path.join(td, fn))
            d = ImageDraw.Draw(im)
            d.rectangle([0, 0, 56, 22], fill=(0, 0, 0))
            d.text((6, 4), f"{idx}s", fill=(255, 255, 255))
            r, c = divmod(idx, cols)
            grid.paste(im, (c * w, r * h))
        grid.save(out_jpg, quality=85)


def build_qa_strip(video_path, out_jpg, dur):
    """6-frame QA strip: 0.5s, 1.5s, 2.2s, dur-2.8s, dur-1.4s, dur-0.15s."""
    os.makedirs(os.path.dirname(out_jpg), exist_ok=True)
    ts = [0.5, 1.5, 2.2, max(0, dur - 2.8), max(0, dur - 1.4), max(0, dur - 0.15)]
    w, h = 270, 480
    strip = Image.new("RGB", (w * len(ts), h), (20, 20, 20))
    with tempfile.TemporaryDirectory() as td:
        for i, t in enumerate(ts):
            p = f"{td}/q_{i}.jpg"
            subprocess.run([
                "ffmpeg", "-y", "-ss", f"{t:.2f}", "-i", video_path,
                "-vframes", "1", "-q:v", "3", p
            ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            im = Image.open(p).resize((w, h))
            d = ImageDraw.Draw(im)
            d.rectangle([0, 0, 145, 26], fill=(0, 0, 0))
            d.text((6, 5), f"t={t:.2f}s ({t-dur:+.1f}s)", fill=(255, 255, 0))
            strip.paste(im, (i * w, 0))
    strip.save(out_jpg, quality=86)


def process_episode(ep, cfg):
    ep_dir = f"{SERIES_DIR}/ep{ep}"
    final_path = f"{ep_dir}/ep{ep}_final.mp4"
    backup_path = f"{ep_dir}/ep{ep}_final_v1_nohook.mp4"
    cs_path = f"{ep_dir}/contact_sheet.jpg"
    qa_path = f"{QA_DIR}/ep{ep}_qa.jpg"

    if not os.path.exists(backup_path):
        shutil.copy2(final_path, backup_path)
        print(f"EP{ep}: backed up to {backup_path}")

    w, h, dur = probe_video(backup_path)
    hook_text = cfg["hook_text"]
    y_frac = cfg.get("y_frac", 0.22)
    cx = cfg.get("cx", 0.5)
    cy = cfg.get("cy", 0.35)
    max_zoom = cfg.get("max_zoom", 1.45)
    zoom_dur = cfg.get("zoom_dur", 2.8)
    zoom_start = max(0.0, dur - zoom_dur)
    dz = max_zoom - 1.0

    with tempfile.TemporaryDirectory() as td:
        hook_png = f"{td}/hook.png"
        render_hook_png(hook_text, w, h, hook_png, y_frac=y_frac)

        # Smooth cosine ease-in-out zoom expression:
        # p = clip((t - zoom_start) / zoom_dur, 0, 1)
        # z = 1 + dz * 0.5 * (1 - cos(PI * p))
        p_expr = f"clip((t-{zoom_start:.3f})/{zoom_dur:.3f},0,1)"
        z_expr = f"(1+{dz:.4f}*0.5*(1-cos(PI*{p_expr})))"

        # Scale up smoothly per frame, then crop fixed w x h centered at (cx, cy) clamped inside frame
        sw_expr = f"trunc(iw*{z_expr}/2)*2"
        sh_expr = f"trunc(ih*{z_expr}/2)*2"
        crop_x = f"clip(iw*{cx:.4f}-{w}/2,0,iw-{w})"
        crop_y = f"clip(ih*{cy:.4f}-{h}/2,0,ih-{h})"

        fc = (
            f"[0:v]scale=w='{sw_expr}':h='{sh_expr}':eval=frame:flags=lanczos,"
            f"crop=w={w}:h={h}:x='{crop_x}':y='{crop_y}',setsar=1[zv];"
            f"[1:v]format=rgba,fade=t=out:st=1.75:d=0.30:alpha=1[ov];"
            f"[zv][ov]overlay=0:0:shortest=1[vout]"
        )

        tmp_out = f"{ep_dir}/ep{ep}_final_tmp.mp4"
        cmd = [
            "ffmpeg", "-y",
            "-i", backup_path,
            "-loop", "1", "-t", f"{dur:.3f}", "-i", hook_png,
            "-filter_complex", fc,
            "-map", "[vout]", "-map", "0:a?",
            "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-c:a", "copy", "-movflags", "+faststart",
            tmp_out
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print(f"EP{ep} FFMPEG ERROR:\n{res.stderr[-1500:]}", file=sys.stderr)
            sys.exit(1)
        os.replace(tmp_out, final_path)

    _, _, new_dur = probe_video(final_path)
    build_contact_sheet(final_path, cs_path, new_dur)
    build_qa_strip(final_path, qa_path, new_dur)
    print(f"EP{ep}: OK orig={dur:.2f}s new={new_dur:.2f}s zoom=1.0->{max_zoom}x@({cx},{cy}) hook={hook_text!r}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="/workspace/minho-series/ops/hook_edit/hooks.json")
    ap.add_argument("episodes", nargs="+", type=int)
    args = ap.parse_args()
    with open(args.config, encoding="utf-8") as f:
        data = json.load(f)
    for ep in args.episodes:
        key = str(ep)
        if key not in data:
            raise KeyError(f"EP{ep} missing from {args.config}")
        process_episode(ep, data[key])


if __name__ == "__main__":
    main()
