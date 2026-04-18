

https://github.com/user-attachments/assets/575e9df2-a473-4046-8062-a7fd95b430e2

# 🛡️ Python-Based Mini SIEM Dashboard

## 🎯 Objective
A security monitoring project designed to ingest system telemetry, detect malicious patterns (like Brute Force), and provide a real-time visualization dashboard.

## 🏗️ Architecture


## 🛠️ Tech Stack
- **Language:** Python
- **Database:** SQLite
- **Dashboard:** Streamlit
- **Data Analysis:** Pandas, Plotly

## 🚀 Setup Steps
1. Clone the repository: `git clone [your-repo-link]`
2. Install dependencies: `pip install -r requirements.txt`
3. Initialize the database: `python db_manager.py`
4. Run the dashboard: `streamlit run app.py`

## 🔎 Detection Capabilities
- **Brute Force Detection:** Flags IPs with 5+ failed login attempts.
- **Admin Monitoring:** Tracks successful admin access.

## 🔮 Future Scope
- Integration with real-time Linux Syslogs.
- AI-based anomaly detection using Isolation Forest.
- MITRE ATT&CK mapping for all alerts.
