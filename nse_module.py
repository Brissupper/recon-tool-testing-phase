import subprocess

class NSEModule:
    def __init__(self, target, use_proxychains=False):
        self.target = target
        self.use_proxychains = use_proxychains
        self.results = {}

    def prompt_scripts(self):
        scripts = {'1': '--script vuln', '2': '--script discovery', '3': '--script exploit', '4': '--script brute'}
        for k, v in scripts.items():
            print(f"{k}. {v}")
        choice = input("Script: ").strip()
        return scripts.get(choice, input("Custom: ").strip())

    def run_scan(self, script):
        cmd = f'nmap {script} {self.target}'
        if self.use_proxychains:
            cmd = f'proxychains {cmd}'
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=600)
            return result.stdout if result.returncode == 0 else f"Error: {result.stderr}"
        except:
            return "Timeout."

    def run(self):
        script = self.prompt_scripts()
        return {'output': self.run_scan(script)}
