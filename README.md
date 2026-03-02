📱 Android APK Static Analysis Platform (MobSF)

A web-based platform to perform static security analysis of Android APKs using MobSF, with a clean dashboard for vulnerability visualization and downloadable reports.

🚀 Features

Upload Android APK files

Static security analysis using MobSF

Vulnerability severity classification (High / Medium / Low)

Interactive dashboard with charts

Downloadable JSON security report

Flask backend + HTML/CSS/JS frontend

🧩 Tech Stack

Backend

Python

Flask

MobSF (REST API)

Frontend

HTML

CSS

JavaScript

Chart.js

📁 Project Structure
Android-Security-Analysis/
├── backend/
│   ├── app.py
│   ├── uploads/
│   ├── reports/
│   ├── scanners/
│   ├── templates/
│   └── static/
├── requirements.txt
└── README.md
⚙️ Prerequisites

Make sure the following are installed:

Python 3.9+

Git

Internet (for Chart.js CDN)

MobSF (local)

🔐 Step 1: Run MobSF (Mandatory)
Download MobSF

Go to: https://github.com/MobSF/Mobile-Security-Framework-MobSF

Download ZIP

Extract it

Start MobSF
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver

✔ Verify:

http://127.0.0.1:8000

✔ Copy MobSF API Key from UI

🧠 Step 2: Configure Backend

Open:

backend/scanners/mobsf_scanner.py

Paste your MobSF API key:

API_KEY = "PASTE_YOUR_MOBSF_API_KEY"
▶️ Step 3: Run Backend
cd backend
pip install -r ../requirements.txt
python app.py

✔ Backend runs at:

http://127.0.0.1:5000
🖥️ Step 4: Use the Application

Open browser

http://127.0.0.1:5000

Upload APK

Click Start Scan

View security report

Download report

📊 Dashboard Output

Pie chart showing severity distribution

Severity counters

Full JSON vulnerability report

🧪 Notes

Static analysis only (no APK execution)

Designed for academic & research use

Can be extended with SonarQube / Android Lint

👥 Team Roles

Member 1: Static Analysis & Security Tools (MobSF)

Member 3: Backend & Automation (Flask, APIs, integration)

📄 License

Academic / Educational Use Only 