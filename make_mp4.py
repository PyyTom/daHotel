import shutil
import subprocess
import sys
from pathlib import Path

SLIDES = [
    ("images/Captura de pantalla 2026-10-29 a las 11.35.18.jpg", 4.5),
    ("images/Captura de pantalla 2026-10-29 a las 12.10.33.png", 3.0),
    ("images/Captura de pantalla 2026-10-29 a las 12.10.48.png", 3.0),
    ("images/Captura de pantalla 2026-10-29 a las 12.10.53.png", 3.0),
    ("images/Captura de pantalla 2026-10-29 a las 12.11.03.png", 3.5),
    ("images/Captura de pantalla 2026-10-29 a las 12.24.06.png", 3.0),
    ("images/Captura de pantalla 2026-10-29 a las 12.24.20.png", 4.0),
    ("images/Captura de pantalla 2026-10-29 a las 12.26.08.png", 3.0),
    ("images/Captura de pantalla 2026-10-29 a las 12.26.45.png", 3.5),
    ("images/Captura de pantalla 2026-10-29 a las 12.27.23.png", 4.0),
]

OUTPUT = Path("daHotel_demo.mp4")
FADE = 0.5  # segundos de transición entre capturas
FPS = 30


def main() -> None:
    if not shutil.which("ffmpeg"):
        sys.exit("Falta ffmpeg. Instálalo con: sudo apt-get update && sudo apt-get install -y ffmpeg")

    repo_root = Path(".")
    missing = [name for name, _ in SLIDES if not (repo_root / name).exists()]
    if missing:
        sys.exit("No se encontraron estos archivos en la raíz:\n- " + "\n- ".join(missing))

    cmd = ["ffmpeg", "-y"]
    for name, dur in SLIDES:
        cmd += ["-loop", "1", "-t", str(dur), "-i", name]

    filters = []
    for i in range(len(SLIDES)):
        filters.append(
            f"[{i}:v]scale=1920:1080:force_original_aspect_ratio=decrease,"
            f"pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=#0f1115,"
            f"setsar=1,fps={FPS},format=yuv420p[v{i}]"
        )

    # Encadenar transiciones xfade
    current_label = "v0"
    elapsed = SLIDES[0][1]
    for i in range(1, len(SLIDES)):
        offset = max(0.0, elapsed - FADE)
        next_label = f"vx{i}"
        filters.append(
            f"[{current_label}][v{i}]xfade=transition=fade:duration={FADE}:offset={offset:.2f}[{next_label}]"
        )
        current_label = next_label
        elapsed += SLIDES[i][1] - FADE

    cmd += [
        "-filter_complex",
        ";".join(filters),
        "-map",
        f"[{current_label}]",
        "-c:v",
        "libx264",
        "-preset",
        "medium",
        "-crf",
        "20",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        str(OUTPUT),
    ]

    subprocess.run(cmd, check=True)
    print(f"Generado: {OUTPUT.resolve()}")


if __name__ == "__main__":
    main()