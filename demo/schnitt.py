"""Joins the rendered frames into the finished demo video (needs ffmpeg).

python demo/schnitt.py <frames dir> <output.mp4> [x264 preset, default: slow]
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FPS, FADE = 25, 0.6
PRESET = sys.argv[3] if len(sys.argv) > 3 else "slow"
BIG, MID, SMALL = 84, 46, 32
# Shot, seconds, captions: (from, to, size, distance from the bottom edge, bold, text)
SHOTS = [
    ("berg", 7, [
        (0.8, 6.3, BIG, 250, True, "BergVision"),
        (1.2, 6.3, MID, 180, False, "Wetterdaten aus Tirol auf Kubernetes"),
        (1.6, 6.3, SMALL, 125, False, "Stilisierte Landschaft, echte Messwerte: Obergurgl, 1941 m"),
    ]),
    ("cluster", 11, [
        (0.8, 3.7, MID, 960, True, "Alle 10 Minuten holt der Sammler neue Messwerte"),
        (4.1, 6.4, MID, 960, True, "PostgreSQL speichert sie dauerhaft"),
        (6.8, 8.6, MID, 960, True, "Grafana zeigt sie an und darf nur lesen"),
        (9.0, 10.6, MID, 960, True, "Alles läuft in einem lokalen Cluster"),
    ]),
    ("kurve", 9, [
        (0.6, 8.5, MID, 1020, True, "Lufttemperatur Obergurgl, 17.12.2026"),
        (0.9, 8.5, SMALL, 972, False, "Fehlende Werte bleiben eine Lücke. Nichts wird erfunden."),
    ]),
    ("dashboard", 8, [
        (0.8, 5.0, MID, 60, True, "Das echte Dashboard mit Warnung bei veralteten Daten"),
    ]),
]
END = 6
END_CARD = [
    (0.6, 110, 330, True, "white", "BergVision"),
    (0.9, 44, 480, False, "white", "Kubernetes  ·  Python  ·  PostgreSQL  ·  Grafana"),
    (1.4, 32, 700, True, "0xFFC46B",
     "Kein Warndienst. Keine Lawinenwarnung. Es gilt der amtliche Lawinenlagebericht."),
    (1.4, 32, 760, False, "0xB8C7DC",
     "Datenquelle: GeoSphere Austria (data.hub.geosphere.at), Lizenz CC BY 4.0"),
]


def drawtext(work, n, body, size, bold, start, stop, x, y, color="white"):
    """One caption that fades in and out; the text sits in a file to avoid escaping."""
    (work / f"t{n}.txt").write_text(body, encoding="utf-8")
    alpha = f"min(1\\,max(0\\,(t-{start})/0.4))*min(1\\,max(0\\,({stop}-t)/0.4))"
    return (f"drawtext=fontfile={'bold' if bold else 'normal'}.ttf:textfile=t{n}.txt"
            f":expansion=none:fontsize={size}:fontcolor={color}:x={x}:y={y}:alpha='{alpha}'"
            ":shadowcolor=black@0.55:shadowx=0:shadowy=2")


def main():
    frames, target = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        shutil.copy("C:/Windows/Fonts/segoeuib.ttf", work / "bold.ttf")
        shutil.copy("C:/Windows/Fonts/segoeui.ttf", work / "normal.ttf")
        inputs, graph, n = [], [], 0
        for i, (name, seconds, captions) in enumerate(SHOTS):
            found = len(list(frames.glob(f"{name}_*.png")))
            if found != seconds * FPS:
                sys.exit(f"{name}: {found} frames instead of {seconds * FPS}")
            inputs += ["-framerate", str(FPS), "-i", str(frames / f"{name}_%04d.png")]
            chain = ["format=yuv444p"]
            # In the curve scene the lower left is taken by the time axis
            x = "w-text_w-110" if name == "kurve" else 110
            for start, stop, size, bottom, bold, body in captions:
                chain.append(drawtext(work, n, body, size, bold, start, stop, x,
                                      f"h-{bottom}-ascent"))
                n += 1
            graph.append(f"[{i}:v]{','.join(chain)},settb=AVTB[v{i}]")
        # End card on the blurred, darkened first shot
        last = len(SHOTS)
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(frames / "berg_0174.png"),
             "-vf", "gblur=sigma=26,eq=brightness=-0.22:saturation=0.8", str(work / "end.png")],
            check=True)
        inputs += ["-loop", "1", "-framerate", str(FPS), "-t", str(END), "-i", "end.png"]
        chain = ["format=yuv444p"]
        for start, size, y, bold, color, body in END_CARD:
            chain.append(drawtext(work, n, body, size, bold, start, END + 9, "(w-text_w)/2", y,
                                  color))
            n += 1
        graph.append(f"[{last}:v]{','.join(chain)},settb=AVTB[v{last}]")
        now, prev = 0.0, "v0"
        for i in range(1, last + 1):
            now += SHOTS[i - 1][1] - FADE
            graph.append(f"[{prev}][v{i}]xfade=transition=fade:duration={FADE}"
                         f":offset={now:.2f}[x{i}]")
            prev = f"x{i}"
        total = now + END
        graph.append(f"[{prev}]fade=in:st=0:d=0.8,fade=out:st={total - 0.8:.2f}:d=0.8,"
                     "format=yuv420p[out]")
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(graph),
             "-map", "[out]", "-c:v", "libx264", "-preset", PRESET, "-crf", "18",
             "-movflags", "+faststart", str(target)],
            cwd=work, check=True)


main()
