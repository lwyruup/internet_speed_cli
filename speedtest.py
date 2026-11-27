import argparse
import sys
import time

import httpx


REQUEST_COUNT = 10
CHUNK_SIZE = 64 * 1024


def measure(url: str, timeout: float) -> None:
    total_bytes = 0
    total_seconds = 0.0

    with httpx.Client(timeout=timeout, follow_redirects=True) as client:
        for number in range(1, REQUEST_COUNT + 1):
            downloaded = 0
            started = time.perf_counter()

            with client.stream("GET", url, headers={"Accept-Encoding": "identity"}) as response:
                response.raise_for_status()
                for chunk in response.iter_raw(chunk_size=CHUNK_SIZE):
                    downloaded += len(chunk)

            elapsed = time.perf_counter() - started
            total_bytes += downloaded
            total_seconds += elapsed
            print(f"Запрос {number:2}/{REQUEST_COUNT}: {elapsed:.3f} с, {downloaded / 1_000_000:.3f} MB")

    average_seconds = total_seconds / REQUEST_COUNT
    speed_mbps = (total_bytes * 8) / (total_seconds * 1_000_000)

    print(f"\nСреднее время запроса: {average_seconds:.3f} с")
    print(f"Общий объем: {total_bytes / 1_000_000:.3f} MB")
    print(f"Скорость скачивания: {speed_mbps:.3f} Mbps")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("--timeout", type=float, default=60.0)
    args = parser.parse_args()

    if not args.url.startswith(("http://", "https://")):
        parser.error("URL должен начинаться с http:// или https://")
    if args.timeout <= 0:
        parser.error("--timeout должен быть больше 0")

    try:
        measure(args.url, args.timeout)
    except httpx.HTTPError as exc:
        print(f"HTTP error: {exc}", file=sys.stderr)
        sys.exit(1)
    except OSError as exc:
        print(f"I/O error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
