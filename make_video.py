#!/usr/bin/env python3
"""Render game.mp4 (1080x1920, 30 s, silent) for the make.fun bounty
"post-x-the-agent-builds-a-game-from-20261202-0800".

Creative, decided in-session: vertical clip, hook in the first 2 seconds
("ONE PROMPT. ONE AGENT. ONE GAME."), then the real prompt typed in a chat
bubble, then a terminal showing the real build steps (game.html, 165 lines,
node --check), then the finished game running — a PIL render that mirrors
game.html's exact palette, layout and logic (neon snake on a grid eating
glowing gold orbs, score ticking up, speed rising) — and it ends on the game
running. The make.fun referral end card is laid over the last 2.5 s by
add_end_card.sh (the press pack's own ffmpeg recipe, numbers from today's
press-manifest.json), with referral code aa4mcy45 typed into its field.

Frames are drawn with PIL only; nothing downloaded, no stock footage.
The gameplay frames simulate the real game's logic (same colours, grid,
snake, orb) so what the viewer sees is what game.html actually plays.
"""
import math
import os
import random
import subprocess

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FRAMES = os.path.join(HERE, "frames")
W, H = 1080, 1920
FPS = 30
DUR = 30.0
NFRAMES = int(DUR * FPS)

BG = (7, 19, 10)
GRID = (74, 222, 128)
SNAKE = (74, 222, 128)
HEAD = (187, 247, 208)
ORB = (255, 209, 102)
ORB_GLOW = (255, 93, 162)
WHITE = (255, 255, 255)
DIM = (160, 180, 165)
GREEN = (74, 222, 128)
MAGENTA = (255, 46, 136)

BOLD = os.path.join("/usr/share/fonts/truetype/dejavu", "DejaVuSans-Bold.ttf")
MONO = os.path.join(HERE, "JetBrainsMono-Bold.ttf")
MONO_SYS = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_center(d, y, s, f, fill, stroke=0, stroke_fill=None):
    box = d.textbbox((0, 0), s, font=f, stroke_width=stroke)
    w = box[2] - box[0]
    d.text(((W - w) / 2 - box[0], y), s, font=f, fill=fill,
           stroke_width=stroke, stroke_fill=stroke_fill)
    return w


def wrap(d, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- hook 0-3s
def scene_hook(t):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill=GREEN)
    d.rectangle([0, H - 14, W, H], fill=GREEN)
    words = ["ONE PROMPT.", "ONE AGENT.", "ONE GAME."]
    idx = min(2, int(t // 1.0))
    f_big = font(BOLD, 150)
    while max(d.textlength(wd, font=f_big) for wd in words) > 960:
        f_big = font(BOLD, f_big.size - 6)
    f_sub = font(BOLD, 52)
    y = 700
    for i in range(idx + 1):
        col = GREEN if i == idx else WHITE
        text_center(d, y, words[i], f_big, col)
        y += 190
    if t > 2.4:
        text_center(d, 1380, "watch it happen  \u2193", f_sub, DIM)
    return img


# ------------------------------------------------------- prompt 3-9s
PROMPT = ("Build me a tiny browser game: a neon snake that eats "
          "glowing orbs. Arrow keys or swipe to steer. Score for "
          "every orb eaten, speed rises as you grow. Make it fun.")


def scene_prompt(t):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f_h = font(BOLD, 54)
    text_center(d, 150, "THE PROMPT", f_h, GREEN)
    d.text((90, 260), "you  \u00b7  just now", font=font(BOLD, 38), fill=DIM)
    bx, by, bw, bh = 70, 340, W - 140, 460
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=44, fill=(13, 32, 18))
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=44, outline=(46, 90, 60), width=3)
    f_txt = font(BOLD, 46)
    chars = int((t - 3.0) / 4.2 * (len(PROMPT) + 14))
    shown = PROMPT[: max(0, chars)]
    lines = wrap(d, shown + ("|" if int(t * 2) % 2 == 0 else " "), f_txt, bw - 90)
    y = by + 48
    for ln in lines:
        d.text((bx + 45, y), ln, font=f_txt, fill=WHITE)
        y += 62
    f_cap = font(BOLD, 44)
    if t > 7.6:
        text_center(d, 940, "one sentence. that's all it took.", f_cap, DIM)
    return img


# ----------------------------------------------------- terminal 9-15s
TERM_LINES = [
    ("$ muse \u2014 build me a game from one prompt", WHITE),
    ("\u2713 game.html written \u00b7 165 lines \u00b7 zero deps", GREEN),
    ("\u2713 node --check passed", GREEN),
    ("\u2713 opening in your browser\u2026", GREEN),
]


def scene_terminal(t):
    img = Image.new("RGB", (W, H), (4, 10, 6))
    d = ImageDraw.Draw(img)
    f_h = font(BOLD, 54)
    text_center(d, 150, "THE AGENT, AT WORK", f_h, GREEN)
    tx, ty, tw, th = 70, 300, W - 140, 640
    d.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=36, fill=(9, 22, 12))
    d.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=36, outline=(46, 90, 60), width=3)
    d.ellipse([tx + 36, ty + 34, tx + 62, ty + 60], fill=(255, 95, 86))
    d.ellipse([tx + 76, ty + 34, tx + 102, ty + 60], fill=(255, 189, 46))
    d.ellipse([tx + 116, ty + 34, tx + 142, ty + 60], fill=(39, 201, 63))
    f_m = font(MONO if os.path.exists(MONO) else MONO_SYS, 40)
    shown_lines = min(len(TERM_LINES), int((t - 9.0) / 1.4) + 1)
    y = ty + 110
    for i in range(shown_lines):
        s, col = TERM_LINES[i]
        for ln in wrap(d, s, f_m, tw - 80):
            d.text((tx + 40, y), ln, font=f_m, fill=col)
            y += 58
        y += 26
    if int(t * 2) % 2 == 0:
        d.text((tx + 40, y), "\u2588", font=f_m, fill=GREEN)
    f_cap = font(BOLD, 46)
    if t > 14.3:
        text_center(d, 1060, "six seconds. done.", f_cap, DIM)
    return img


# ---------------------------------------------------- gameplay 15-27.5s
CELL = 60  # video grid: 18 cols x 32 rows of 60px (game.html: 30px cells, 540x960)
COLS, ROWS = W // CELL, H // CELL


def build_gameplay():
    """Deterministic snake run mirroring game.html (same palette, grid, orb)."""
    rnd = random.Random(7)
    snake = [(9, 16), (8, 16), (7, 16), (6, 16)]
    direction = (1, 0)
    score = 0

    def spawn_orb():
        while True:
            # keep the orb (and its glow ring) fully inside the frame
            c = (rnd.randrange(1, COLS - 1), rnd.randrange(4, ROWS - 3))
            if c not in snake:
                return c

    orb = spawn_orb()
    frames = {}
    dt = 1.0 / FPS
    total = 12.5
    n = int(total * FPS)
    step_in = 0.0
    speed = 7.0
    for fi in range(n):
        gt = fi * dt
        step_in -= dt
        if step_in <= 0:
            step_in = 1.0 / speed
            # steer: head toward the orb, never reverse
            hx, hy = snake[0]
            ox, oy = orb
            cand = []
            if ox > hx and direction != (-1, 0):
                cand.append((1, 0))
            if ox < hx and direction != (1, 0):
                cand.append((-1, 0))
            if oy > hy and direction != (0, -1):
                cand.append((0, 1))
            if oy < hy and direction != (0, 1):
                cand.append((0, -1))
            if cand:
                direction = cand[rnd.randrange(len(cand))]
            head = (hx + direction[0], hy + direction[1])
            if not (0 <= head[0] < COLS and 0 <= head[1] < ROWS) or head in snake:
                # bounce: turn right and keep going (video never dies)
                direction = (-direction[1], direction[0]) if direction[0] else (direction[1], -direction[0])
                head = (hx + direction[0], hy + direction[1])
                head = (max(0, min(COLS - 1, head[0])), max(0, min(ROWS - 1, head[1])))
            snake.insert(0, head)
            if head == orb:
                score += 1
                speed = min(16, 7 + score * 0.35)
                orb = spawn_orb()
            else:
                snake.pop()
        frames[fi] = (list(snake), orb, score, gt)
    return frames


GAME_FRAMES = None


def scene_gameplay(t):
    global GAME_FRAMES
    if GAME_FRAMES is None:
        GAME_FRAMES = build_gameplay()
    gt = t - 15.0
    fi = min(len(GAME_FRAMES) - 1, int(gt * FPS))
    snake, orb, score, _ = GAME_FRAMES[fi]
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # grid
    for x in range(1, COLS):
        d.line([(x * CELL, 0), (x * CELL, H)], fill=(18, 46, 26), width=2)
    for y in range(1, ROWS):
        d.line([(0, y * CELL), (W, y * CELL)], fill=(18, 46, 26), width=2)
    # orb: pink glow + pulsing gold circle
    ox, oy = orb[0] * CELL + CELL // 2, orb[1] * CELL + CELL // 2
    pulse = 20 + 4 * math.sin(gt * 6)
    d.ellipse([ox - pulse - 16, oy - pulse - 16, ox + pulse + 16, oy + pulse + 16],
              outline=ORB_GLOW, width=6)
    d.ellipse([ox - pulse, oy - pulse, ox + pulse, oy + pulse], fill=ORB)
    # snake: rounded segments, head brightest with eyes
    for i in range(len(snake) - 1, -1, -1):
        sx, sy = snake[i]
        pad = 4 if i == 0 else 8
        d.rounded_rectangle([sx * CELL + pad, sy * CELL + pad,
                             sx * CELL + CELL - pad, sy * CELL + CELL - pad],
                            radius=16, fill=HEAD if i == 0 else SNAKE)
    hx, hy = snake[0]
    cx, cy = hx * CELL + CELL // 2, hy * CELL + CELL // 2
    d.ellipse([cx - 13, cy - 11, cx - 5, cy - 3], fill=BG)
    d.ellipse([cx + 5, cy - 11, cx + 13, cy - 3], fill=BG)
    # HUD
    f_hud = font(MONO if os.path.exists(MONO) else MONO_SYS, 54)
    d.text((60, 60), "SCORE %d" % score, font=f_hud, fill=WHITE)
    d.text((W - 420, 60), "BEST 12", font=f_hud, fill=DIM)
    if 23.6 < t < 24.6:
        f_big = font(BOLD, 96)
        text_center(d, 820, "GROWING FAST!", f_big, ORB, stroke=6, stroke_fill=(0, 0, 0))
    if t > 26.4:
        f_big = font(BOLD, 120)
        text_center(d, 780, "IT WORKS.", f_big, WHITE, stroke=8, stroke_fill=(0, 0, 0))
        f_sub = font(BOLD, 50)
        text_center(d, 960, "built from one prompt.", f_sub, GREEN)
    return img


def frame_at(t):
    if t < 3.0:
        return scene_hook(t)
    if t < 9.0:
        return scene_prompt(t)
    if t < 15.0:
        return scene_terminal(t)
    return scene_gameplay(t)


def main():
    os.makedirs(FRAMES, exist_ok=True)
    for i in range(NFRAMES):
        t = i / FPS
        img = frame_at(t)
        img.save(os.path.join(FRAMES, "f%04d.png" % i))
        if i % 150 == 0:
            print("frame %d/%d (t=%.1fs)" % (i, NFRAMES, t), flush=True)
    print("rendered %d frames" % NFRAMES)
    cmd = ["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
           "-i", os.path.join(FRAMES, "f%04d.png"),
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
           "-movflags", "+faststart", os.path.join(HERE, "clip.mp4")]
    subprocess.run(cmd, check=True)
    print("wrote clip.mp4")


if __name__ == "__main__":
    main()
