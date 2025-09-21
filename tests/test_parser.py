from log_analyzer.parser import parse_line
from datetime import timezone

def test_parse_line_ok():
    line = '127.0.0.1 - - [10/Oct/2000:13:55:36 +0300] "GET /index.html HTTP/1.1" 200 123 "-" "UA"'
    rec = parse_line(line)
    assert rec is not None
    assert rec["ip"] == "127.0.0.1"
    assert rec["status"] == 200
    assert rec["uri"] == "/index.html"
    assert rec["ts"].tzinfo == timezone.utc
