from datetime import datetime, timezone
from log_analyzer.stats import aggregate

def dt(s):
    return datetime.fromisoformat(s).replace(tzinfo=timezone.utc)

def test_aggregate_basic():
    records = [
        {"ts": dt("2025-01-01T00:00:00"), "ip":"1.1.1.1","method":"GET","uri":"/a","status":200,"size":100,"referer":"","agent":""},
        {"ts": dt("2025-01-01T00:01:00"), "ip":"1.1.1.2","method":"GET","uri":"/a","status":404,"size":0,"referer":"","agent":""},
    ]
    res = aggregate(records, top=5)
    assert res["total_requests"] == 2
    assert res["unique_ips"] == 2
    assert res["top_uris"][0][0] == "/a"
