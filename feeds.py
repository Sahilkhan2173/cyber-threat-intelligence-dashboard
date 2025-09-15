import requests
from datetime import datetime
from db import insert_lookup

def pull_urlhaus_recent(limit=50) -> int:
    """Pull recent malicious URLs from URLHaus (no API key required)."""
    try:
        r = requests.post("https://urlhaus-api.abuse.ch/v1/urls/recent/")
        j = r.json()
        urls = j.get("urls", [])[:limit]
        added = 0
        for u in urls:
            doc = {
                "type": "url",
                "value": u.get("url"),
                "score": 80,
                "tags": ["feed","urlhaus"],
                "sources": ["URLHaus"],
                "details": {"payload": u, "source":"URLHaus"},
                "created_at": datetime.utcnow(),
            }
            insert_lookup(doc)
            added += 1
        return added
    except Exception:
        return 0
