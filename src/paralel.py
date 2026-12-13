import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
import time
from PIL import Image

from src.serial import checksum_seq, detect_eggs_in_image


def _process_one_image(args: tuple[int, str, int]) -> tuple[int, int]:
    idx, img_path, vote_threshold = args
    with Image.open(img_path) as im:
        px = list(im.convert("L").getdata())
    count = detect_eggs_in_image(px, vote_threshold=vote_threshold)
    return idx, count


def run_paralel(data_dir: str, workers: int, vote_threshold: int = 28) -> dict:
    t0 = time.perf_counter()
    meta_path = os.path.join(data_dir, "meta.json")
    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)

    n = meta["n"]
    true_counts: list[int] = meta["true_counts"]
    tasks = [
        (i, os.path.join(data_dir, f"img_{i:05d}.png"), vote_threshold)
        for i in range(n)
    ]

    results_map: dict[int, int] = {}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for idx, count in pool.map(_process_one_image, tasks):
            results_map[idx] = count

    pred_counts = [results_map[i] for i in range(n)]
    elapsed = time.perf_counter() - t0
    total_detected = sum(pred_counts)
    exact_matches = sum(1 for a, b in zip(pred_counts, true_counts) if a == b)
    cs_pred = checksum_seq(pred_counts)
    cek_val = checksum_seq([total_detected, exact_matches, cs_pred])

    return {
        "n": n,
        "workers": workers,
        "elapsed_sec": elapsed,
        "total_detected": total_detected,
        "exact_matches": exact_matches,
        "cs_pred_counts": cs_pred,
        "cek_val": cek_val,
        "pred_counts": pred_counts,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Versi paralel Kasus 1")
    parser.add_argument("--data", type=str, default="data", help="Folder data masukan")
    parser.add_argument("--worker", type=int, default=1, help="Jumlah worker proses")
    parser.add_argument("--threshold", type=int, default=28, help="Ambang suara Hough")
    args = parser.parse_args()

    res = run_paralel(args.data, workers=max(1, args.worker), vote_threshold=args.threshold)
    print(f"Worker            : {res['workers']}")
    print(f"Waktu inti paralel: {res['elapsed_sec']:.3f} detik (N={res['n']})")
    print(f"Total telur       : {res['total_detected']}")
    print(f"Cocok eksak       : {res['exact_matches']}/{res['n']}")
    print(f"CS hitungan       : {res['cs_pred_counts']}")
    print(f"Cek gabungan      : {res['cek_val']}")


if __name__ == "__main__":
    main()
