import subprocess

class NiktoModule:
    def __init__(self, nmap_results, use_proxychains=False):
        self.nmap_results = nmap_results
        self.use_proxychains = use_proxychains
        self.targets = self.extract_web_ports()
        self.results = {}

    def extract_web_ports(self):
        targets = []
        if 'nmap' in self.nmap_results and 'open_ports' in self.nmap_results['nmap']:
            target_ip = self.nmap_results.get('target', '127.0.0.1')
            for line in self.nmap_results['nmap']['open_ports']:
                if '80/tcp' in line:
                    targets.append(f"{target_ip}:80")
                elif '443/tcp' in line:
                    targets.append(f"{target_ip}:443")
        return targets

    def prompt_options(self):
        options = []
        if input("-Tuning x? (y/n): ").lower() == 'y':
            options.append(f'-Tuning {input("Level: ").strip()}')
        if input("-evasion 1? (y/n): ").lower() == 'y':
            options.append('-evasion 1')
        if input("-maxtime? (y/n): ").lower() == 'y':
            options.append(f'-maxtime {input("Seconds: ").strip()}')
        if input("-pause? (y/n): ").lower() == 'y':
            options.append(f'-pause {input("Seconds: ").strip()}')
        if input("-useproxy? (y/n): ").lower() == 'y':
            options.append(f'-useproxy {input("Proxy: ").strip()}')
        return ' '.join(options)

    def run_scan(self, target, options):
        cmd = f'nikto -h {target} {options}'
        if self.use_proxychains:
            cmd = f'proxychains {cmd}'
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=600)
            return result.stdout if result.returncode == 0 else f"Error: {result.stderr}"
        except:
            return "Timeout."

    def advise_attacks(self, output):
        advice = []
        if 'SQL' in output:
            advice.append("SQL injection: Use sqlmap.")
        if 'XSS' in output:
            advice.append("XSS: Test with payloads.")
        if 'misconfiguration' in output:
            advice.append("Misconfig: Brute directories or exploit with Metasploit.")
        return advice

    def run(self):
        if not self.targets:
            print("No web ports from Nmap.")
            return None
        options = self.prompt_options()
        for target in self.targets:
            output = self.run_scan(target, options)
            self.results[target] = output
            advice = self.advise_attacks(output)
            print(f"Advice for {target}: {advice}")
        return self.results
