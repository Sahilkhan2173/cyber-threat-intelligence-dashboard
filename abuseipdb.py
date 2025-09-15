import os, requests
from dotenv import load_dotenv
load_dotenv()
ABUSEIPDB_API_KEY = os.getenv("ABUSEIPDB_API_KEY")
TIMEOUT = 20

def abuseipdb_check(ip: str):
    if not ABUSEIPDB_API_KEY:
        return None
    try:
        url = "https://api.abuseipdb.com/api/v2/check"
        headers = {"Key": ABUSEIPDB_API_KEY, "Accept": "application/json"}
        params = {"ipAddress": ip, "maxAgeInDays": 90}
        r = requests.get(url, headers=headers, params=params, timeout=TIMEOUT)
        data = r.json().get("data", {})
        return {
            "source": "AbuseIPDB","type":"ip","value": ip,
            "abuseConfidenceScore": data.get("abuseConfidenceScore", 0),
            "totalReports": data.get("totalReports", 0),
            "countryCode": data.get("countryCode"),
            "isp": data.get("isp"),"domain": data.get("domain"),
            "usageType": data.get("usageType"),
            "link": f"https://www.abuseipdb.com/check/{ip}",
        }
    except Exception:
        return None
