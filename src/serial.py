import argparse
import json
import math
import os
import time
from PIL import Image

WIDTH = 512
HEIGHT = 512
RADII = list(range(18, 25))
MIN_DIST = 30
MOD_CS = (1 << 61) - 1


def build_circle_offsets(radii: list[int]) -> dict[int, list[tuple[int, int]]]:
    offsets: dict[int, list[tuple[int, int]]] = {}
    for r in radii:
        pts = set()
        steps = max(36, int(2 * math.pi * r * 2))
        for s in range(steps):
            ang = (2.0 * math.pi * s) / steps
            dx = int(round(r * math.cos(ang)))
            dy = int(round(r * math.sin(ang)))
            pts.add((dx, dy))
        offsets[r] = list(pts)
    return offsets


CIRCLE_OFFSETS = build_circle_offsets(RADII)


def checksum_seq(values: list[int]) -> int:
    total = 0
    for k, val in enumerate(values):
        total = (total + (k + 1) * int(val)) % MOD_CS
    return total


def detect_eggs_in_image(pixels: list[int], vote_threshold: int = 28) -> int:
    edge_coords: list[tuple[int, int]] = []
    for y in range(1, HEIGHT - 1):
        row_off = y * WIDTH
        up_off = (y - 1) * WIDTH
        dn_off = (y + 1) * WIDTH
        for x in range(1, WIDTH - 1):
            idx = row_off + x
            gx = abs(pixels[idx + 1] - pixels[idx - 1])
            gy = abs(pixels[dn_off + x] - pixels[up_off + x])
            if gx + gy >= 85:
                edge_coords.append((x, y))

    acc = [0] * (WIDTH * HEIGHT)
    for x, y in edge_coords:
        for r in RADII:
            for dx, dy in CIRCLE_OFFSETS[r]:
                cx = x - dx
                cy = y - dy
                if 0 <= cx < WIDTH and 0 <= cy < HEIGHT:
                    acc[cy * WIDTH + cx] += 1

    candidates: list[tuple[int, int, int]] = []
    for y in range(HEIGHT):
        row_off = y * WIDTH
        for x in range(WIDTH):
            v = acc[row_off + x]
            if v >= vote_threshold:
                candidates.append((v, x, y))

    candidates.sort(key=lambda item: (-item[0], item[2], item[1]))

    selected: list[tuple[int, int]] = []
    min_dist_sq = MIN_DIST * MIN_DIST
    for _, x, y in candidates:
        too_close = False
        for sx, sy in selected:
            dx = x - sx
            dy = y - sy
            if dx * dx + dy * dy < min_dist_sq:
                too_close = True
                break
        if not too_close:
            selected.append((x, y))

    return len(selected)


def run_serial(data_dir: str, vote_threshold: int = 28) -> dict:
    t0 = time.perf_counter()
    meta_path = os.path.join(data_dir, "meta.json")
    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)

    n = meta["n"]
    true_counts: list[int] = meta["true_counts"]
    pred_counts: list[int] = []

    for i in range(n):
        img_path = os.path.join(data_dir, f"img_{i:05d}.png")
        with Image.open(img_path) as im:
            px = list(im.convert("L").getdata())
        pred_counts.append(detect_eggs_in_image(px, vote_threshold=vote_threshold))

    elapsed = time.perf_counter() - t0
    total_detected = sum(pred_counts)
    exact_matches = sum(1 for a, b in zip(pred_counts, true_counts) if a == b)
    cs_pred = checksum_seq(pred_counts)
    cek_val = checksum_seq([total_detected, exact_matches, cs_pred])

    return {
        "n": n,
        "elapsed_sec": elapsed,
        "total_detected": total_detected,
        "exact_matches": exact_matches,
        "cs_pred_counts": cs_pred,
        "cek_val": cek_val,
        "pred_counts": pred_counts,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Versi serial Kasus 1")
    parser.add_argument("--data", type=str, default="data", help="Folder data masukan")
    parser.add_argument("--threshold", type=int, default=28, help="Ambang suara Hough")
    args = parser.parse_args()

    res = run_serial(args.data, vote_threshold=args.threshold)
    print(f"Waktu inti serial : {res['elapsed_sec']:.3f} detik (N={res['n']})")
    print(f"Total telur       : {res['total_detected']}")
    print(f"Cocok eksak       : {res['exact_matches']}/{res['n']}")
    print(f"CS hitungan       : {res['cs_pred_counts']}")
    print(f"Cek gabungan      : {res['cek_val']}")


if __name__ == "__main__":
    main()
