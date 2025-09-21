import argparse
import json
import csv
from datetime import datetime, timezone
from typing import Optional

from .parser import iter_parsed
from .stats import aggregate

def parse_iso8601_utc(s: Optional[str]):
    if not s:
        return None
    try:
        if s.endswith("Z"):
            return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)
        return datetime.fromisoformat(s).astimezone(timezone.utc)
    except Exception:
        raise SystemExit(f"Неверный формат даты/времени: {s}")

def cmd_analyze(args):
    recs = iter_parsed(args.input)
    res = aggregate(
        recs,
        since=parse_iso8601_utc(args.since),
        until=parse_iso8601_utc(args.until),
        top=args.top,
    )

    if args.format == "json":
        print(json.dumps(res, ensure_ascii=False, indent=2))
    elif args.format == "csv":
        if not args.out:
            args.out = "summary.csv"
        with open(args.out, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["metric", "value"])
            writer.writerow(["total_requests", res["total_requests"]])
            writer.writerow(["unique_ips", res["unique_ips"]])
            writer.writerow(["bytes_total", res["bytes_total"]])
            writer.writerow(["error_rate", res["error_rate"]])
            for code, cnt in res["status_distribution"].items():
                writer.writerow([f"status_{code}", cnt])
        if args.out_top:
            with open(args.out_top, "w", newline="", encoding="utf-8") as f2:
                w2 = csv.writer(f2)
                w2.writerow(["uri", "count"])
                for uri, cnt in res["top_uris"]:
                    w2.writerow([uri, cnt])
        else:
            print(json.dumps({"top_uris": res["top_uris"]}, ensure_ascii=False, indent=2))
    else:
        raise SystemExit("Поддерживаются форматы: json, csv")

def build_parser():
    p = argparse.ArgumentParser(prog="loganalyzer", description="CLI лог-анализатор Nginx/Apache")
    sub = p.add_subparsers(required=True)

    a = sub.add_parser("analyze", help="Проанализировать лог")
    a.add_argument("input", help="Путь к лог-файлу (access.log)")
    a.add_argument("--since", help="Начало интервала (ISO8601, напр. 2025-09-22T00:00:00Z)")
    a.add_argument("--until", help="Конец интервала (ISO8601, не включительно)")
    a.add_argument("--top", type=int, default=10, help="Топ N URI")
    a.add_argument("--format", choices=["json", "csv"], default="json")
    a.add_argument("--out", help="Путь для summary.csv (для --format csv)")
    a.add_argument("--out-top", help="Путь для top_uris.csv (для --format csv)")
    a.set_defaults(func=cmd_analyze)

    return p

def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)
