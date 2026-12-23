#!/usr/bin/env python3
"""Download the Iraq-wide pivot export from Overpass, trying several servers.

Usage:
    python3 tools/overpass_fetch.py QUERY.overpassql OUT.json
"""
import json, sys, time, urllib.parse, urllib.request

SERVERS = ["https://overpass-api.de/api/interpreter",
           "https://overpass.private.coffee/api/interpreter",
           "https://maps.mail.ru/osm/tools/overpass/api/interpreter"]


def main(qpath, out):
    q = open(qpath).read()
    data = urllib.parse.urlencode({"data": q}).encode()
    for attempt in range(3):
        for url in SERVERS:
            try:
                req = urllib.request.Request(url, data=data, headers={"User-Agent": "iraq_pivot_mapper monthly snapshot"})
                body = urllib.request.urlopen(req, timeout=1200).read()
                d = json.loads(body)
                ways = sum(1 for e in d.get("elements", []) if e["type"] == "way" and "geometry" in e)
                if ways < 100:
                    raise ValueError(f"only {ways} pivot ways: refusing a suspiciously small export")
                open(out, "wb").write(body)
                print(f"{url}: {ways} pivot ways, osm_base {d['osm3s']['timestamp_osm_base']}")
                return
            except Exception as e:
                print(f"{url} failed: {e}", file=sys.stderr)
        time.sleep(60 * (attempt + 1))
    sys.exit("every Overpass server failed")


if __name__ == "__main__":
    main(*sys.argv[1:3])
