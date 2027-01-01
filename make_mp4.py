from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}


def find_images(images_dir: Path) -> list[Path]:
    if not images_dir.is_dir():
        raise FileNotFoundError(f"No se encontró la carpeta de imágenes: {images_dir}")
    files = [
        p for p in images_dir.iterdir()
        if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
    ]
    files.sort(key=lambda p: p.name.lower())
    if not files:
        raise ValueError(f"No hay imágenes compatibles en {images_dir}")
    return files


def build_video(
    images: list[Path],
    output_path: Path,
    duration_per_slide: float = 3.5,
    fade_duration: float = 0.6,
    width: int = 1280,
    height: int = 720,
    fps: int = 30,
) -> None:
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("ffmpeg no está instalado. Ejecuta: sudo apt-get install -y ffmpeg")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    n = len(images)

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        segment_paths: list[Path] = []

        # 1) Normalizar cada imagen a un clip con zoom suave (Ken Burns)
        total_frames = max(1, int(round(duration_per_slide * fps)))
        for idx, img in enumerate(images):
            seg_out = tmp_path / f"seg_{idx:03d}.mp4"
            vf = (
                f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
                f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=#0f172a,"
                f"zoompan=z='min(zoom+0.0008,1.12)':d={total_frames}:s={width}x{height}:fps={fps},"
                f"format=yuv420p"
            )
            cmd = [
                "ffmpeg", "-y",
                "-loop", "1",
                "-i", str(img),
                "-vf", vf,
                "-t", f"{duration_per_slide:.3f}",
                "-c:v", "libx264",
                "-preset", "veryfast",
                "-crf", "22",
                "-pix_fmt", "yuv420p",
                "-an",
                str(seg_out),
            ]
            subprocess.run(cmd, check=True)
            segment_paths.append(seg_out)

        # 2) Unir clips con crossfade (o concat simple si solo hay 1 imagen)
        if n == 1 or fade_duration <= 0 or duration_per_slide <= fade_duration * 1.5:
            concat_list = tmp_path / "concat.txt"
            concat_list.write_text(
                "\n".join(f"file '{p.as_posix()}'" for p in segment_paths) + "\n",
                encoding="utf-8",
            )
            cmd = [
                "ffmpeg", "-y",
                "-f", "concat",
                "-safe", "0",
                "-i", str(concat_list),
                "-c:v", "libx264",
                "-preset", "medium",
                "-crf", "20",
                "-pix_fmt", "yuv420p",
                "-movflags", "+faststart",
                str(output_path),
            ]
            subprocess.run(cmd, check=True)
            return

        inputs: list[str] = []
        for p in segment_paths:
            inputs.extend(["-i", str(p)])

        filters: list[str] = []
        step = duration_per_slide - fade_duration
        current_label = "[0:v]"

        for i in range(1, n):
            next_label = f"[v{i:02d}]"
            offset = step * i
            filters.append(
                f"{current_label}[{i}:v]xfade=transition=fade:duration={fade_duration:.3f}:offset={offset:.3f}{next_label}"
            )
            current_label = next_label

        cmd = [
            "ffmpeg", "-y",
            *inputs,
            "-filter_complex", ";".join(filters),
            "-map", current_label,
            "-c:v", "libx264",
            "-preset", "medium",
            "-crf", "20",
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            str(output_path),
        ]
        subprocess.run(cmd, check=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Genera un MP4 breve con las imágenes de daHotel/images."
    )
    parser.add_argument(
        "--images-dir",
        type=Path,
        default=Path("images"),
        help="Carpeta con las capturas (por defecto: images)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("dist/daHotel_promo.mp4"),
        help="Ruta del MP4 de salida (por defecto: dist/daHotel_promo.mp4)",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=3.5,
        help="Segundos por imagen (por defecto: 3.5)",
    )
    parser.add_argument(
        "--fade",
        type=float,
        default=0.6,
        help="Duración del fundido entre imágenes en segundos (por defecto: 0.6)",
    )
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    parser.add_argument("--fps", type=int, default=30)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        images = find_images(args.images_dir)
        print(f"Encontradas {len(images)} imágenes en {args.images_dir}")
        build_video(
            images=images,
            output_path=args.output,
            duration_per_slide=args.duration,
            fade_duration=args.fade,
            width=args.width,
            height=args.height,
            fps=args.fps,
        )
        print(f"Vídeo generado en: {args.output}")
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())