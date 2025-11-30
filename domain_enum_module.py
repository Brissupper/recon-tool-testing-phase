import dns.resolver
import subprocess

class DomainEnumModule:
    def __init__(self, domain, use_proxychains=False):
        self.domain = domain
        self.use_proxychains = use_proxychains
        self.results = []

    def dns_enum(self):
        subs = []
        try:
            with open('wordlist.txt', 'r') as f:
                for word in f:
                    sub = f"{word.strip()}.{self.domain}"
                    try:
                        dns.resolver.resolve(sub, 'A')
                        subs.append(sub)
                    except:
                        pass
        except FileNotFoundError:
            print("Wordlist missing.")
        return subs

    def tool_enum(self):
        cmd = f'amass enum -d {self.domain}'
        if self.use_proxychains:
            cmd = f'proxychains {cmd}'
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)
            return result.stdout.split('\n') if result.returncode == 0 else []
        except:
            return []

    def run(self):
        dns_subs = self.dns_enum()
        tool_subs = self.tool_enum()
        self.results = list(set(dns_subs + tool_subs))
        return {'subdomains': self.results}
