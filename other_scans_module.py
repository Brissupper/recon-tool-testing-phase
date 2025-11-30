import subprocess
import requests
import whois

class OtherScansModule:
    def __init__(self, target, use_proxychains=False):
        self.target = target  # IP, domain, or URL
        self.use_proxychains = use_proxychains
        self.results = {}

    def dir_brute(self, url):
        """Brute-force directories using Gobuster."""
        cmd = f'gobuster dir -u {url} -w wordlist.txt -t 10 --timeout 10s'  # Assumes wordlist.txt exists; adjust path
        if self.use_proxychains:
            cmd = f'proxychains {cmd}'
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)
            if result.returncode == 0:
                # Parse output for found paths
                lines = result.stdout.split('\n')
                found = [line.split()[0] for line in lines if 'Status:' in line]
                return {'output': result.stdout, 'found_paths': found}
            else:
                return {'error': result.stderr}
        except subprocess.TimeoutExpired:
            return {'error': 'Timeout'}
        except FileNotFoundError:
            return {'error': 'Gobuster not installed or wordlist missing'}

    def whois_lookup(self):
        """Perform WHOIS lookup on the target."""
        try:
            w = whois.whois(self.target)
            return {
                'registrar': w.registrar,
                'creation_date': str(w.creation_date),
                'expiration_date': str(w.expiration_date),
                'name_servers': w.name_servers,
                'full': str(w)
            }
        except Exception as e:
            return {'error': str(e)}

    def osint_censys(self):
        """Query Censys.io for host info (requires API)."""
        api_id = input("Censys API ID (from censys.io): ").strip()
        api_secret = input("Censys API Secret: ").strip()
        if not api_id or not api_secret:
            return {'error': 'API credentials required'}
        url = f"https://search.censys.io/api/v2/hosts/{self.target}"
        headers = {'Authorization': f'Basic {api_id}:{api_secret}'}
        try:
            resp = requests.get(url, headers=headers, timeout=30)
            if resp.status_code == 200:
                data = resp.json()
                return {
                    'ip': data.get('ip'),
                    'services': [s.get('service_name') for s in data.get('services', [])],
                    'vulns': data.get('vulnerabilities', [])
                }
            else:
                return {'error': f'API error {resp.status_code}: {resp.text}'}
        except requests.RequestException as e:
            return {'error': str(e)}

    def osint_hunter(self):
        """Query Hunter.io for emails (requires API)."""
        api_key = input("Hunter.io API key: ").strip()
        if not api_key:
            return {'error': 'API key required'}
        url = f"https://api.hunter.io/v2/domain-search?domain={self.target}&api_key={api_key}"
        try:
            resp = requests.get(url, timeout=30)
            if resp.status_code == 200:
                data = resp.json()
                return {
                    'emails': [e['value'] for e in data.get('data', {}).get('emails', [])],
                    'pattern': data.get('data', {}).get('pattern')
                }
            else:
                return {'error': f'API error {resp.status_code}'}
        except requests.RequestException as e:
            return {'error': str(e)}

    def run(self):
        """Run all scans and collect results."""
        print(f"Running other scans on {self.target}...")
        
        # WHOIS
        self.results['whois'] = self.whois_lookup()
        
        # Directory brute if target is a URL
        if self.target.startswith(('http://', 'https://')):
            self.results['dir_brute'] = self.dir_brute(self.target)
        else:
            self.results['dir_brute'] = {'error': 'Target not a URL'}
        
        # OSINT
        if input("Run Censys OSINT? (y/n): ").lower() == 'y':
            self.results['censys'] = self.osint_censys()
        if input("Run Hunter.io OSINT? (y/n): ").lower() == 'y':
            self.results['hunter'] = self.osint_hunter()
        
        return self.results
