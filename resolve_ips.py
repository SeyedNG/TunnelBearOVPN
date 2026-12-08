#!/usr/bin/env python3
"""Resolve every `remote <host> <port>` domain found in the .ovpn files of a zip
and write the result to a JSON map: {"gr.lazerpenguin.com": "1.2.3.4", ...}

usage: resolve_ips.py <openvpn.zip> <out.json>

If a domain cannot be resolved, the previous value in <out.json> is kept (if any),
so a temporary DNS failure never wipes a working IP.
"""
import json, re, socket, sys, zipfile

zip_path, out_path = sys.argv[1], sys.argv[2]

try:
    with open(out_path, encoding="utf-8") as f:
        old = json.load(f)
except Exception:
    old = {}

hosts = set()
with zipfile.ZipFile(zip_path) as z:
    for name in z.namelist():
        if "__MACOSX" in name or not re.search(r"\.ovpn(\.txt)?$", name, re.I):
            continue
        text = z.read(name).decode("utf-8", "replace")
        for m in re.finditer(r"^\s*remote\s+(\S+)", text, re.M):
            hosts.add(m.group(1))

result = {}
for host in sorted(hosts):
    if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", host):   # already an IP
        continue
    try:
        ip = socket.getaddrinfo(host, 443, socket.AF_INET, socket.SOCK_STREAM)[0][4][0]
        result[host] = ip
    except OSError as e:
        print(f"WARN: cannot resolve {host}: {e}", file=sys.stderr)
        if host in old:
            result[host] = old[host]

if not result:
    sys.exit("No hosts could be resolved")

with open(out_path, "w", encoding="utf-8") as f:
    json.dump(result, f, indent=1, sort_keys=True)
    f.write("\n")
print(f"Resolved {len(result)}/{len(hosts)} hosts")
