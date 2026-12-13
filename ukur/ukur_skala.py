import argparse
import csv
import os
import platform
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from src.paralel import run_paralel
from src.serial import run_serial


def worker_counts(logical_cores: int) -> list[int]:
    candidates = [1, 2, 4, 8, 16]
    counts = [c for c in candidates if c < logical_cores]
    if logical_cores >= 1 and logical_cores not in counts:
        counts.append(logical_cores)
    counts.sort()
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description="Ukur skala PTS Kasus 1")
    parser.add_argument("--data", type=str, default="data", help="Folder data masukan")
    parser.add_argument("--out", type=str, default="hasil/ukur_skala.csv", help="Path CSV keluaran")
    parser.add_argument("--repeats", type=int, default=3, help="Minimal ulangan per konfigurasi")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    cores = os.cpu_count() or 1
    cpu_name = platform.processor() or "Unknown CPU"
    os_info = f"{platform.system()} {platform.release()}"
    py_ver = platform.python_version()

    rows: list[tuple[str, int, float, int]] = []
    n_val = 0

    for rep in range(1, args.repeats + 1):
        res_s = run_serial(args.data)
        n_val = res_s["n"]
        rows.append(("serial", rep, round(res_s["elapsed_sec"], 4), res_s["cek_val"]))

    for w in worker_counts(cores):
        for rep in range(1, args.repeats + 1):
            res_p = run_paralel(args.data, workers=w)
            n_val = res_p["n"]
            rows.append((str(w), rep, round(res_p["elapsed_sec"], 4), res_p["cek_val"]))

    cmd_str = f"python ukur/ukur_skala.py --data {args.data} --out {args.out} --repeats {args.repeats}"
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        f.write(f"# mesin: {cpu_name}, {cores} core logis, {os_info}, Python {py_ver}\n")
        f.write(f"# perintah: {cmd_str}\n")
        f.write(f"# N: {n_val}\n")
        writer = csv.writer(f)
        writer.writerow(["worker", "ulangan", "detik", "cek"])
        for r in rows:
            writer.writerow(r)

    print(f"CSV tersimpan di {args.out}")


if __name__ == "__main__":
    main()
