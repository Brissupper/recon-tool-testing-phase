import subprocess

class WhatWebModule:
    def __init__(self, targets, use_proxychains=False):
        self.targets = targets
        self.use_proxychains = use_proxychains
        self.results = {}

    def prompt_options(self):
        options = []
        if input("--aggression? (y/n): ").lower() == 'y':
            options.append(f'--aggression {input("1-4: ").strip()}')
        if input("--proxy? (y/n): ").lower() == 'y':
            options.append(f'--proxy {input("URL: ").strip()}')
        return ' '.join(options)

    def run_scan(self, target, options):
        cmd = f'whatweb {target} {options}'
        if self.use_proxychains:
            cmd = f'proxychains {cmd}'
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)
            return result.stdout if result.returncode == 0 else f"Error: {result.stderr}"
        except:
            return "Timeout."

    def run(self):
        options = self.prompt_options()
        for target in self.targets:
            self.results[target] = self.run_scan(target, options)
        return self.results
