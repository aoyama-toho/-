#!/usr/bin/env python3
"""Generate PWA icons (sound bars on paper background) without external fonts."""
import os
from PIL import Image, ImageDraw

BG = (247, 243, 234)
RING = (156, 61, 46)
BAR = (43, 38, 32)

def make(size, path):
    img = Image.new("RGB", (size, size), BG)
    d = ImageDraw.Draw(img)
    m = size * 0.07
    d.ellipse([m, m, size - m, size - m], outline=RING, width=max(2, int(size * 0.02)))
    # sound bars: 5 vertical rounded bars, heights like a voice waveform
    heights = [0.22, 0.38, 0.52, 0.38, 0.22]
    bw = size * 0.075
    gap = size * 0.055
    total = bw * 5 + gap * 4
    x = (size - total) / 2
    cy = size / 2
    for h in heights:
        bh = size * h
        d.rounded_rectangle([x, cy - bh / 2, x + bw, cy + bh / 2], radius=bw / 2, fill=BAR)
        x += bw + gap
    img.save(path)
    print("wrote", path)

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "icons")
    os.makedirs(out, exist_ok=True)
    for s in (180, 192, 512):
        make(s, os.path.join(out, f"icon-{s}.png"))
