#!/bin/bash
set -e

cd /workspace

python3 - << 'PYEOF'
import json
from collections import Counter

total_requests = 0
unique_ips = set()
status_codes = Counter()

with open("access.log", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total_requests += 1
        unique_ips.add(line.split()[0])
        # Common Log Format: the status code is the first field after the
        # quoted request section.
        status_codes[line.split('"')[2].split()[0]] += 1

report = {
    "total_requests": total_requests,
    "unique_ips": len(unique_ips),
    "status_codes": dict(status_codes),
}

with open("report.json", "w") as f:
    json.dump(report, f, indent=2)

print(json.dumps(report))
PYEOF
