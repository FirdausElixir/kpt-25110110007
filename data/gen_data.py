import argparse
import json
import math
import os
import random
from PIL import Image, ImageDraw

WIDTH = 512
HEIGHT = 512
MOD_CS = (1 << 61) - 1


def rng_i(seed: int, i: int) -> random.Random:
    return random.Random(seed * 1000003 + i)


def checksum_seq(values: list[int]) -> int:
    total = 0
    for k, val in enumerate(values):
        total = (total + (k + 1) * int(val)) % MOD_CS
    return total


def generate_one(seed: int, i: int) -> tuple[Image.Image, int]:
    rng = rng_i(seed, i)

    bg_val = rng.randint(30, 50)
    img = Image.new("L", (WIDTH, HEIGHT), color=bg_val)
    draw = ImageDraw.Draw(img)

    num_eggs = rng.randint(20, 60)
    placed: list[tuple[int, int, int]] = []
    max_attempts = 5000
    attempts = 0

    while len(placed) < num_eggs and attempts < max_attempts:
        attempts += 1
        r = rng.randint(18, 24)
        margin = r + 3
        if WIDTH - 2 * margin <= 0 or HEIGHT - 2 * margin <= 0:
            break
        cx = rng.randint(margin, WIDTH - margin - 1)
        cy = rng.randint(margin, HEIGHT - margin - 1)

        overlap = False
        for px, py, pr in placed:
            dist = math.hypot(cx - px, cy - py)
            if dist < (r + pr + 2):
                overlap = True
                break

        if overlap:
            continue

        fill_val = rng.randint(150, 180)
        edge_val = rng.randint(200, 240)

        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill_val)
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline=edge_val, width=2)
        placed.append((cx, cy, r))

    noise_bytes = rng.randbytes(WIDTH * HEIGHT)
    pixels = list(img.getdata())
    noisy_pixels = [
        max(0, min(255, p + (-10 + (noise_bytes[idx] % 21))))
        for idx, p in enumerate(pixels)
    ]

    out_img = Image.new("L", (WIDTH, HEIGHT))
    out_img.putdata(noisy_pixels)
    return out_img, len(placed)


def generate_dataset(n: int, seed: int, out_dir: str) -> dict:
    os.makedirs(out_dir, exist_ok=True)
    counts = []
    for i in range(n):
        img, count = generate_one(seed, i)
        img.save(os.path.join(out_dir, f"img_{i:05d}.png"))
        counts.append(count)

    meta = {
        "seed": seed,
        "n": n,
        "true_counts": counts,
        "total_true_eggs": sum(counts),
        "cs_true_counts": checksum_seq(counts),
    }
    with open(os.path.join(out_dir, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f)
    return meta


def main() -> None:
    parser = argparse.ArgumentParser(description="Generator data Kasus 1 (Hitung telur)")
    parser.add_argument("--n", type=int, required=True, help="Jumlah gambar")
    parser.add_argument("--seed", type=int, required=True, help="SEED = NIM")
    parser.add_argument("--out", type=str, default="data", help="Folder keluaran")
    args = parser.parse_args()

    meta = generate_dataset(args.n, args.seed, args.out)
    print(f"Selesai membuat {meta['n']} gambar di '{args.out}' (total telur asli: {meta['total_true_eggs']})")


if __name__ == "__main__":
    main()
