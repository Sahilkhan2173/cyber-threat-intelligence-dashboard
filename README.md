🛡️ Cyber Threat Intelligence (CTI) Dashboard
📌 Project Overview

This project is a Cyber Threat Intelligence Dashboard built with Flask (Python) and SQLite.
It provides an interface for analyzing and visualizing Indicators of Compromise (IOCs) like IPs, domains, URLs, and file hashes.
The system integrates threat intelligence feeds and APIs to help analysts detect and monitor malicious activity.

✅ Developed as part of my Cybersecurity coursework.
✅ Can be showcased as a portfolio project on GitHub.

🎯 Objectives

Develop a centralized dashboard for threat intelligence.

Support real-time IOC lookups (IP, domain, URL, hash).

Integrate with external threat intelligence feeds & APIs.

Provide visual reports and exportable history for analysis.

🚀 Features

📊 Dashboard: Real-time statistics, daily lookup trends, top sources.

🔍 Lookup Tool: Search IPs, domains, URLs, hashes.

🌐 Feed Integration: Pulls malicious URLs from URLHaus.

🧩 APIs Supported:

VirusTotal
 (for IP/Domain/URL/File Hash analysis)

AbuseIPDB
 (for IP reputation)

📝 History: Stores results, allows tagging, CSV export.

🎨 UI/UX: Dark theme, responsive (Bootstrap + Chart.js).

📂 Project Structure
cti-dashboard/
│── app.py              # Main Flask application
│── db.py               # SQLite database models & functions
│── requirements.txt    # Dependencies
│── .env.example        # Example environment variables
│── templates/          # HTML templates (Dashboard, Lookup, History)
│── static/css/         # Custom styles
│── static/js/          # Chart.js scripts
│── services/           # API integrations (VirusTotal, AbuseIPDB, Feeds)
│── scripts/            # Helper scripts (sample data loader)
│── README.md           # Documentation & report

⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/YOUR-USERNAME/cti-dashboard.git
cd cti-dashboard

2️⃣ Create virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Configure environment variables

Copy .env.example → .env and add your API keys (optional):

FLASK_SECRET=dev-secret
DEBUG=1
VT_API_KEY=your-virustotal-api-key
ABUSEIPDB_API_KEY=your-abuseipdb-api-key


Even without API keys, the app still works (with feed + demo data).

5️⃣ Run the application
python app.py


Visit: http://127.0.0.1:5000

📊 How It Works
🖥️ Dashboard

Shows total IOCs, breakdown by type, daily lookup trends, and top sources.

Auto-updates when you pull feeds or perform lookups.

🔍 Lookup Page

Enter IP, Domain, URL, or File Hash.

Queries VirusTotal & AbuseIPDB (if API keys available).

Saves results in the database for future reference.

📜 History Page

Displays all past lookups with tags and sources.

Allows analysts to add tags for categorization.

Export history as CSV for offline reporting.

🌐 Feed Pull

Click “Pull Recent Threat Feed” to import malicious URLs from URLHaus.

These entries show up in the dashboard and history.

🖼️ Demo Screenshot

(Add your own screenshot here when you push to GitHub 👇)

🧪 Example IOC Inputs

IP: 8.8.8.8

Domain: example.com

URL: http://malware.test

Hash: 44d88612fea8a8f36de82e1278abb02f

📄 Academic Report (Short)
🔹 Introduction

Cyber Threat Intelligence (CTI) involves collecting, analyzing, and visualizing information about malicious activities and indicators of compromise (IOCs). This project implements a CTI Dashboard that integrates external feeds and APIs to help analysts detect threats.

🔹 Methodology

Backend: Built with Flask + SQLite.

APIs Integrated: VirusTotal, AbuseIPDB.

Feeds: URLHaus for malicious URLs.

Frontend: Bootstrap for UI, Chart.js for visualization.

Workflow:

User enters IOC → System queries APIs → Saves results → Updates Dashboard.

User can pull feeds → New IOCs are added → Dashboard updates.

🔹 Results

Working web dashboard with lookup, history, and visualization.

IOC storage with tagging and CSV export.

Successfully integrated real-time feed data.

🔹 Conclusion

This project demonstrates how threat intelligence can be centralized in a single dashboard. It improves detection, monitoring, and reporting of malicious activity. The system is extendable to more feeds and can be deployed in enterprise networks.

📌 Future Enhancements

Add more feeds (AlienVault OTX, MISP).

Role-based authentication (Analyst/Admin).

Cloud deployment (Heroku/AWS).

Integration with SIEM tools.