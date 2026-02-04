PROJECT NAME : Web Vulnerability Scanner 
COMPANY NAME : CODTECH IT SOLUTIONS 
NAME : VALLALA VINAY KUMAR 
INTERN ID : CTIS4502 
DURATION : 6 WEEKS 
MENTOR NAME : NEELA SANTHOSH KUMAR

Overview :

The Web Vulnerability Scanner is a Python-based security tool designed to identify common web application vulnerabilities through automated scanning.
It helps security learners and penetration testers understand how vulnerabilities are discovered in real-world applications.

The tool performs safe, educational vulnerability checks such as:

Open port detection

Directory and file enumeration

Basic authentication brute-force (wordlist-based)

Input-based vulnerability testing (SQLi, XSS – basic level)

This project is intended strictly for educational and authorized testing purposes.

Features :

Target-based scanning (IP or domain)

Port scanning for common services

Directory and file brute-forcing

Login brute-force testing using wordlists

Basic vulnerability checks

Modular and extendable design

Technologies Used :

Python 3

socket

requests

urllib

threading

Wordlist-based enumeration

HTTP request handling

Project Structure :
web_vuln_scanner/
│
├── main.py                   # Main controller
├── port_scanner.py           # Port scanning module
├── dir_scanner.py            # Directory brute-force module
├── brute_force.py            # Login brute-force module
├── report_generator.py       # Scan report creation
├── README.md
│
├── wordlists/
│   ├── directories.txt       # Directory wordlist
│   └── passwords.txt         # Password wordlist
│
└── reports/
    └── scan_report.txt       # Generated reports

⚙️ Requirements

Python 3.8+

Internet connection (for external targets)

Wordlists for brute-force and directory scanning

Install Required Libraries
pip install requests

How to Run the Scanner
Clone the Repository
git clone https://github.com/USERNAME/web_vuln_scanner.git
cd web_vuln_scanner

Run the Tool
python main.py

Enter Target Information

Target IP or Domain

Select scanning modules

Provide wordlist paths (if required)

Supported Scan Types :

Module	Description
Port Scanner	Detects open ports on the target
Directory Scan	Finds hidden directories and files
Brute Force	Attempts login using wordlists
Vulnerability Check	Tests for basic web vulnerabilities

Scan results are saved automatically

Reports include:

Open ports

Discovered directories

Successful login attempts

Identified weaknesses

Educational Value :

This project helps understand:

Web attack surfaces

How scanners work internally

HTTP request manipulation

Brute-force techniques

Secure coding practices

Ethical hacking fundamentals

Ideal for:

Cybersecurity students

Pentesting beginners

TryHackMe / HTB learners

Disclaimer :

This tool is developed for educational purposes only.
Unauthorized scanning of websites or systems without permission is illegal.

