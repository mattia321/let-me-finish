"""Download the SEP-28k-Extended label files and the podcast episodes that are still online, as 16 kHz mono WAV.

Safe to stop and restart: finished episodes are skipped and files only get their final name once complete.
Each web host gets at most two connections, with a growing wait when it answers 429.

  python -m lmf.download [--limit N]
"""
import argparse
import csv
import subprocess
import time
import urllib.error
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

from .paths import AUDIO, LABELS, LIVE_SHOWS

REPO = "https://raw.githubusercontent.com/th-nuernberg/ml-stuttering-events-dataset-extended/HEAD/"
UA = {"User-Agent": "Mozilla/5.0"}


def fetch(url, dest, tries=6):
    part = dest.with_name(dest.name + ".part")
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r, open(part, "wb") as f:
                want = int(r.headers.get("Content-Length") or 0)
                while chunk := r.read(1 << 18):
                    f.write(chunk)
            if want and part.stat().st_size != want:
                raise OSError(f"short read {part.stat().st_size}/{want}")
            part.replace(dest)
            return
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or i == tries - 1:
                raise
            retry = e.headers.get("Retry-After", "")
            time.sleep(min(int(retry) if retry.isdigit() else 15 * 2 ** i, 300))
        except OSError:
            if i == tries - 1:
                raise
            time.sleep(5 * (i + 1))


def episode(row):
    url, show, ep = row["url"].strip(), row["Show"].strip(), row["EpId"].strip()
    wav = AUDIO / show / f"{ep}.wav"
    if wav.exists():
        return show, ep, "ok"
    wav.parent.mkdir(parents=True, exist_ok=True)
    src = wav.with_suffix(".src")
    try:
        if not src.exists():
            fetch(url, src)
        tmp = wav.with_name(f"{ep}.tmp.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1", "-ar", "16000", str(tmp)],
                       check=True, capture_output=True)
        tmp.replace(wav)
        src.unlink()
        return show, ep, "ok"
    except Exception as e:
        return show, ep, f"{type(e).__name__}: {e}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, help="only the first N episodes of each show")
    a = ap.parse_args()
    LABELS.mkdir(parents=True, exist_ok=True)
    for n in ("SEP-28k-Extended_clips.csv", "SEP-28k-Extended_episodes.csv"):
        if not (LABELS / n).exists():
            fetch(REPO + n, LABELS / n)
    with open(LABELS / "SEP-28k-Extended_episodes.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f, skipinitialspace=True) if r["Show"].strip() in LIVE_SHOWS]
    shows, hosts = defaultdict(int), defaultdict(list)
    for r in rows:
        shows[r["Show"]] += 1
        if a.limit is None or shows[r["Show"]] <= a.limit:
            hosts[urlparse(r["url"].strip()).netloc].append(r)
    print({h: len(v) for h, v in hosts.items()}, flush=True)
    pools = [ThreadPoolExecutor(2) for _ in hosts]
    jobs = [p.submit(episode, r) for p, v in zip(pools, hosts.values()) for r in v]
    bad = []
    for i, j in enumerate(jobs, 1):
        show, ep, msg = j.result()
        if msg != "ok":
            bad.append((show, ep, msg))
        print(f"{i}/{len(jobs)} {show}/{ep} {msg}", flush=True)
    print(f"DONE ok={len(jobs) - len(bad)} failed={len(bad)}", *bad, sep="\n", flush=True)


if __name__ == "__main__":
    main()
