Beast Recon Tool

A Comprehensive Reconnaissance Tool for Ethical Penetration Testing and Cybersecurity Research

Created by Brissupper
Version: 1.0
License: MIT
Table of Contents

    Overview
    Features
    Requirements
    Installation
    Configuration
    Usage
    Deployment Options
    Modules Breakdown
    Ethical Use and Disclaimer
    Contributing
    Credits
    License

Overview

Beast Recon Tool is a powerful, modular command-line reconnaissance suite designed for ethical hackers, penetration testers, and cybersecurity researchers. It automates advanced scanning, OSINT gathering, vulnerability detection, and attack suggestion using AI-trained models on CVE data. Built with evasion techniques (e.g., proxychains, delays) and anonymity in mind, it covers the full recon lifecycle from domain enumeration to exploit recommendations.

Inspired by ethical hacking methodologies (e.g., OSCP-style recon), this tool integrates tools like Nmap, Shodan, Nikto, and more into a unified interface.Focusing on post-exploitation and zero-day evasion.

Key Philosophy: "Recon is 80% of the battle—own systems ethically."
Features

    Modular Design: 9 interchangeable modules for targeted recon.
    Evasion & Anonymity: Built-in proxychains, delays, decoys, and CAPTCHA handling.
    AI-Powered Suggestions: Trains on CVE data to recommend attacks (e.g., Metasploit modules).
    Comprehensive Scans: Nmap, Google Dorks, Shodan, Nikto, WhatWeb, NSE scripts, domain enumeration, directory brute-forcing, WHOIS, OSINT (Censys, Hunter.io).
    Output & Reporting: JSON exports, attack advice, and cross-module integration.
    Extensibility: Easy to add plugins or integrate with Metasploit/Kali tools.
    Anonymity First: Tor/VPN support; no telemetry or logging without consent.

Requirements

    OS: Linux (Ubuntu/Debian recommended), macOS, or Windows (via WSL).
    Python: 3.8+.
    External Tools:
        Nmap, Nikto, WhatWeb, Gobuster, Amass, Proxychains4, Tor.
        Install via: sudo apt install nmap nikto whatweb gobuster amass proxychains4 tor.
    Wordlists: Download seclists (e.g., wordlist.txt for brute-forcing).
    APIs: Shodan, Censys, Hunter.io (free tiers available; user provides keys).
    Hardware: 4GB RAM minimum; faster for large scans.

Installation

    Clone the Repository:

    git clone https://github.com/brissupper/beast-recon-tool.git
    cd beast-recon-tool

    Install Python Dependencies:

    pip install -r requirements.txt

    Install External Tools:

    sudo apt update
    sudo apt install nmap nikto whatweb gobuster amass proxychains4 tor

    Setup Wordlists:
        Place wordlist.txt (e.g., from https://github.com/danielmiessler/SecLists) in the root directory.

    Test Installation:
        Run python main.py and select a basic scan (e.g., Nmap on localhost).

Configuration

    Proxychains: Edit /etc/proxychains.conf to add proxies/Tor (default: socks5 127.0.0.1 9050 for Tor).
    APIs: Provide keys in prompts (not stored).
    Evasion: Enable globally in main.py for all scans.
    Cache: CVE model auto-caches to cve_model.pkl for faster loads.

Usage

Run the tool: python main.py
Main Menu

    Nmap Scan: Choose scan types (-sS, -sV), add evasion (delays, decoys), and target IPs/domains.
    Google Dorks: Select categories (e.g., File Types, Login Pages), handle CAPTCHAs, and scrape results.
    Shodan Query: Enter API key and query (e.g., IP or vuln searches).
    Nikto Scan: Auto-targets web ports (80/443) from Nmap; add options like -evasion.
    WhatWeb Scan: Fingerprint web tech on targets.
    NSE Scripts: Run Nmap scripts (vuln, discovery).
    Domain/Subdomain Enumeration: DNS brute and Amass integration.
    Other Scans: Dir brute (Gobuster), WHOIS, OSINT (Censys/Hunter).
    CVE AI Advice: Analyze all results and suggest attacks (e.g., "Use sqlmap for SQL vuln").
    Exit & Export: Saves results to recon_results.json.

Example Workflow

    Enable proxychains globally.
    Run Nmap on a target to find ports.
    Use Nikto for web vuln scans.
    Query Shodan for exposed services.
    Get CVE AI advice for next steps.

Command-Line Flags (Advanced)

    Run with python main.py --help (if added) for verbose mode.

Deployment Options

    Local: Follow installation steps.
    Executable: Use PyInstaller: pyinstaller --onefile main.py; distribute main binary.
    Docker: Build from provided Dockerfile; run docker run -it recon-tool.
    Cloud: Deploy container to AWS/DigitalOcean for remote access.
    Package: Install via PyPI after pip install beast-recon-tool.

Modules Breakdown

    Nmap Module: Stealth scans with evasion flags.
    Google Dorks Module: CAPTCHA-aware searches.
    Shodan Module: API-driven queries.
    Nikto Module: Web vuln scans with custom options.
    WhatWeb Module: Tech fingerprinting.
    NSE Module: Nmap scripting.
    Domain Enum Module: Subdomain discovery.
    Other Scans Module: Brute-forcing, WHOIS, OSINT.
    CVE AI Module: ML-trained advice on exploits.

Ethical Use and Disclaimer

This tool is for authorized ethical hacking, penetration testing, and cybersecurity education only. Unauthorized use (e.g., scanning without permission) is illegal and may result in criminal charges.

    Always obtain written consent before scanning targets.
    Use in controlled environments (e.g., bug bounty scopes, personal labs).
    Brissupper assumes no liability for misuse.
    Follow laws like CFAA (US) or GDPR (EU).

If in doubt, consult a legal expert.
Contributing

Fork the repo, make changes, and submit a PR. Focus on:

    New modules (e.g., IoT scanning).
    Bug fixes or evasion improvements.
    Documentation updates.

Credits

    Creator: Brissupper
    Inspirations: OWASP, Exploit-DB, Kali Linux tools.
    Libraries: Shodan, Selenium, Scikit-Learn, etc.

License

MIT License. See LICENSE file for details.

For issues or features, open a GitHub issue. Happy hunting—ethically! 🐺
