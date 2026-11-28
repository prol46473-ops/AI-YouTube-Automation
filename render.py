
import os
import math
import random
import subprocess
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 720, 1280
FPS = 15
DURATION = 20

os.makedirs("output", exist_ok=True)

def get_font(size):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"
    ]
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

title_font = get_font(54)
subtitle_font = get_font(30)

random.seed(12)
snow = [
    (random.randrange(WIDTH), random.randrange(HEIGHT),
     random.randrange(2, 6), random.uniform(15, 55))
    for _ in range(110)
]

command = [
    "ffmpeg", "-y",
    "-f", "rawvideo",
    "-pix_fmt", "rgb24",
    "-s", f"{WIDTH}x{HEIGHT}",
    "-r", str(FPS),
    "-i", "-",
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-movflags", "+faststart",
    "output/winter_video.mp4"
]

process = subprocess.Popen(command, stdin=subprocess.PIPE)

try:
    for frame in range(FPS * DURATION):
        t = frame / FPS
        img = Image.new("RGB", (WIDTH, HEIGHT), (13, 25, 48))
        draw = ImageDraw.Draw(img)

        # Winter night sky
        for y in range(HEIGHT):
            shade = int(25 + 35 * y / HEIGHT)
            draw.line((0, y, WIDTH, y),
                      fill=(10, shade, min(90, shade + 35)))

        # Snowy hills
        draw.ellipse((-180, 650, 850, 1500),
                     fill=(205, 220, 232))
        draw.ellipse((250, 720, 1000, 1450),
                     fill=(235, 240, 245))

        # Cozy cabin
        draw.rectangle((150, 490, 570, 1050),
                       fill=(83, 49, 39))
        draw.polygon([(110, 510), (360, 270), (610, 510)],
                     fill=(45, 37, 43))
        draw.polygon([(110, 510), (360, 270), (610, 510)],
                     outline=(225, 235, 245), width=12)

        # Warm glowing windows
        glow = int(205 + 25 * math.sin(t * 3))
        draw.rectangle((205, 590, 330, 760),
                       fill=(glow, 137, 54))
        draw.rectangle((390, 590, 515, 760),
                       fill=(glow, 137, 54))
        draw.line((267, 590, 267, 760), fill=(90, 55, 35), width=8)
        draw.line((452, 590, 452, 760), fill=(90, 55, 35), width=8)

        # Fireplace
        draw.rectangle((260, 810, 460, 1030),
                       fill=(35, 25, 24))
        draw.rectangle((280, 830, 440, 1010),
                       fill=(10, 10, 15))
        flame = int(200 + 35 * math.sin(t * 8))
        draw.ellipse((315, 900, 405, 1000),
                     fill=(flame, 75, 12))
        draw.ellipse((340, 860, 385, 980),
                     fill=(255, 190, 55))
        draw.rectangle((250, 1020, 470, 1050),
                       fill=(115, 75, 52))

        # Falling snow
        for x, y, radius, speed in snow:
            sy = int((y + t * speed) % HEIGHT)
            sx = int(x + math.sin(t + y) * 8)
            draw.ellipse((sx, sy, sx + radius, sy + radius),
                         fill=(245, 248, 255))

        # Title
        title = "WINTER MAGIC"
        box = draw.textbbox((0, 0), title, font=title_font)
        draw.text(((WIDTH - (box[2] - box[0])) // 2, 100),
                  title, font=title_font, fill=(255, 245, 220))

        subtitle = "Cozy winter evening"
        box = draw.textbbox((0, 0), subtitle, font=subtitle_font)
        draw.text(((WIDTH - (box[2] - box[0])) // 2, 175),
                  subtitle, font=subtitle_font,
                  fill=(225, 230, 240))

        process.stdin.write(img.tobytes())

finally:
    process.stdin.close()

result = process.wait()

if result != 0:
    raise RuntimeError("FFmpeg video rendering failed")

print("Video created: output/winter_video.mp4")

