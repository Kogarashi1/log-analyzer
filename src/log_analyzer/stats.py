from collections import Counter
from datetime import datetime
from typing import Dict, Any, Optional, Iterable

def within(dt, since: Optional[datetime], until: Optional[datetime]) -> bool:
    if since and dt < since:
        return False
    if until and dt >= until:
        return False
    return True

def aggregate(records: Iterable[Dict[str, Any]], *, since=None, until=None, top=10) -> Dict[str, Any]:
    total = 0
    status_ctr = Counter()
    uri_ctr = Counter()
    ips = set()
    bytes_total = 0

    for r in records:
        if not within(r["ts"], since, until):
            continue
        total += 1
        status_ctr[r["status"]] += 1
        uri_ctr[r["uri"]] += 1
        ips.add(r["ip"])
        bytes_total += r["size"]

    errors = sum(c for s, c in status_ctr.items() if 400 <= s < 600)
    error_rate = (errors / total) if total else 0.0

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "bytes_total": bytes_total,
        "status_distribution": dict(sorted(status_ctr.items())),
        "top_uris": uri_ctr.most_common(top),
        "error_rate": round(error_rate, 4),
    }
