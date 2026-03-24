"Autonomous Cyber Defense System"

This project is an AI-powered cybersecurity platform built using:
- Python
- Streamlit
- Pandas
- Scikit-learn

Core functionality:
- Simulates real-time cyber attacks
- Uses AI (Isolation Forest) for anomaly detection
- Automatically classifies attack types:
  (DDoS, Brute Force, Port Scan, Data Exfiltration, Beaconing)
- Predicts future risk levels
- Displays live logs and attack analytics
- Provides an interactive dashboard with Start/Stop/Reset controls
- Uses a modular architecture

Project structure:
- core/ → brain.py (AI engine), predictor.py (risk prediction)
- sim/ → stream.py (attack simulation)
- ui/ → styles.py (UI design)
- app.py → main application
- requirements.txt