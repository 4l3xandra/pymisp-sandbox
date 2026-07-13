# Automated MISP Threat Fetcher

A Python automation script designed to query a local Malware Information Sharing Platform (MISP) instance and extract high-priority threat intelligence.

### 1. Requirements
* Python 3.x
* A running instance of MISP

### 2. Installation
Clone the repository and install the required Python libraries:
```bash
pip install pymisp python-dotenv urllib3
```

### 3. Configuration
Create a hidden .env file in the same directory as the script. Add your MISP instance IP and your API key:

MISP_URL=https://[YOUR-MISP-IP]

MISP_KEY=[YOUR_API_KEY]

### 4. Run the tool
```bash
python misp_search.py
```
