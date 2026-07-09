# 🛡️ Phishing URL Detector

A desktop application built with **Python** and **CustomTkinter** that analyzes URLs and detects potential phishing attempts using rule-based security checks.

## ✨ Features

* Detects IP addresses used instead of domain names
* Detects long URLs
* Detects HTTP instead of HTTPS
* Detects the `@` symbol in URLs
* Detects hyphens (`-`) in domain names
* Detects excessive dots in domains
* Detects suspicious keywords
* Detects URL shortening services
* Validates URL format
* Detects suspicious domain extensions
* Detects unusual ports
* Detects excessive subdomains
* Calculates a Risk Score
* Displays reasons for suspicious URLs
* Modern graphical interface using CustomTkinter

## 🛠 Technologies Used

* Python 3
* CustomTkinter
* urllib.parse
* ipaddress

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/Mjdalturaysi/Phishing-URL-Detector
```

Move into the project folder:

```bash
cd Phishing-URL-Detector
```

Install the required package:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

```bash
py main.py
```


### High Risk URL

Place your screenshot here.

```
screenshots/high-risk.png
```

## 📂 Project Structure

```
Phishing-URL-Detector/
│
├── detector.py
├── ui.py
├── main.py
├── requirements.txt
├── README.md
├── screenshots/
│   ├── home.png
│   ├── safe.png
│   └── high-risk.png
└── .gitignore
```

## 📄 License

This project is created for learning and educational purposes.
By Mjd Alturaysi