import os, base64, requests
from dotenv import load_dotenv
load_dotenv()
VT_API_KEY = os.getenv("VT_API_KEY")
BASE = "https://www.virustotal.com/api/v3"
HEADERS = {"x-apikey": VT_API_KEY} if VT_API_KEY else {}
TIMEOUT = 20

def _b64_url_id(url: str) -> str:
    return base64.urlsafe_b64encode(url.encode()).decode().strip("=")

def vt_lookup(ioc_type: str, value: str):
    if not VT_API_KEY:
        return None
    try:
        if ioc_type == "ip":
            r = requests.get(f"{BASE}/ip_addresses/{value}", headers=HEADERS, timeout=TIMEOUT)
            data = r.json().get("data", {}).get("attributes", {})
        elif ioc_type == "domain":
            r = requests.get(f"{BASE}/domains/{value}", headers=HEADERS, timeout=TIMEOUT)
            data = r.json().get("data", {}).get("attributes", {})
        elif ioc_type == "url":
            url_id = _b64_url_id(value)
            r = requests.get(f"{BASE}/urls/{url_id}", headers=HEADERS, timeout=TIMEOUT)
            data = r.json().get("data", {}).get("attributes", {})
        elif ioc_type == "hash":
            r = requests.get(f"{BASE}/files/{value}", headers=HEADERS, timeout=TIMEOUT)
            data = r.json().get("data", {}).get("attributes", {})
        else:
            return None
        last = data.get("last_analysis_stats", {})
        score = int((last.get("malicious",0) + last.get("suspicious",0)) * 10)
        score = min(max(score, 0), 100)
        link_map = {
            "ip": f"https://www.virustotal.com/gui/ip-address/{value}",
            "domain": f"https://www.virustotal.com/gui/domain/{value}",
            "url": f"https://www.virustotal.com/gui/url/{_b64_url_id(value)}",
            "hash": f"https://www.virustotal.com/gui/file/{value}",
        }
        return {
            "source":"VirusTotal","type":ioc_type,"value":value,"score":score,
            "malicious": last.get("malicious",0),"suspicious": last.get("suspicious",0),
            "harmless": last.get("harmless",0),"undetected": last.get("undetected",0),
            "link": link_map[ioc_type]
        }
    except Exception:
        return None
