import re
from datetime import datetime, timezone
from typing import Iterator, Optional, Dict, Any

# Combined Log Format (Apache/Nginx)
COMBINED_RE = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<ts>[^\]]+)\] '
    r'"(?P<method>[A-Z]+) (?P<uri>\S+)(?: HTTP/(?P<httpver>\d\.\d))?" '
    r'(?P<status>\d{3}) (?P<size>\S+) "(?P<referer>[^"]*)" "(?P<agent>[^"]*)"'
)

def parse_apache_time(s: str) -> datetime:
    # Example: 10/Oct/2000:13:55:36 +0300
    return datetime.strptime(s, "%d/%b/%Y:%H:%M:%S %z").astimezone(timezone.utc)

def parse_line(line: str) -> Optional[Dict[str, Any]]:
    m = COMBINED_RE.match(line)
    if not m:
        return None
    d = m.groupdict()
    size = 0 if d["size"] == "-" else int(d["size"])
    return {
        "ip": d["ip"],
        "ts": parse_apache_time(d["ts"]),
        "method": d["method"],
        "uri": d["uri"],
        "status": int(d["status"]),
        "size": size,
        "referer": d["referer"],
        "agent": d["agent"],
    }

def iter_parsed(path: str) -> Iterator[Dict[str, Any]]:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            rec = parse_line(line.strip())
            if rec:
                yield rec
