# Phishing URL Detector

## About
A Python-based cybersecurity project that analyzes URLs using predefined security indicators and calculates a risk score.

## Features
- Suspicious keyword detection
- IP address detection
- URL length checking
- Special character detection
- Risk score calculation
- URL classification
- Scan history using CSV
- Search previous scans
- Security report generation

## Technologies
- Python
- CSV
- Regular Expressions
- urllib.parse

## Project Structure
- `main.py` - Main menu and user interaction
- `analyzer.py` - URL analysis and risk scoring
- `file_manager.py` - CSV file operations
- `report.py` - History, search and report generation

## How to Run

Run the following command from the project directory:

```bash
python main.py
```

## Disclaimer
This project is developed for educational purposes. Its rule-based detection system may produce false positives and false negatives. It does not guarantee that a URL is safe or malicious.
:::Before proceeding: Check scan_history.csv. Remove any private URLs or personal information. You can upload the CSV with only its headings or sample records.
