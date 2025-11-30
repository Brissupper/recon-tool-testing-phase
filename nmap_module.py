import subprocess
import json
import sys
import time
import random

class NmapModule:
    def __init__(self, target, use_proxychains=False):
        self.target = target
        self.use_proxychains = use_proxychains
        self.results = {}

    def educate_anonymity(self):
        if self.use_proxychains:
            print("INFO: Proxychains enabled for routing through proxies/Tor.")
            print("Config: /etc/proxychains.conf with Tor (socks5 127.0.0.1 9050).")
        else:
            print("WARNING: No anonymity—scans may expose IP.")

    def prompt_scan_type(self):
        scans = {
            '1': '-sS (SYN stealth)',
            '2': '-sT (TCP connect)',
            '3': '-sV (version detect)',
            '4': '-sU (UDP)',
            '5': '-A (aggressive)',
            '6': 'Custom'
        }
        for k, v in scans.items():
            print(f"{k}. {v}")
        choice = input("Scan type: ").strip()
        return scans.get(choice, input("Custom flags: ").strip()).split()[0] if choice != '6' else input("Custom: ").strip()

    def prompt_evasion(self):
        flags = []
        if input("Add delay? (y/n): ").lower() == 'y':
            flags.append(f'--scan-delay {input("Delay (s): ").strip()}')
        if input("Decoys? (y/n): ").lower() == 'y':
            flags.append(f'--decoy {input("IPs: ").strip()}')
        if input("MTU frag? (y/n): ").lower() == 'y':
            flags.append(f'--mtu {input("MTU: ").strip()}')
        return ' '.join(flags)

    def build_command(self, scan_flags, evasion_flags):
        cmd = f'nmap {scan_flags} {evasion_flags} {self.target}'
        if self.use_proxychains:
            cmd = f'proxychains {cmd}'
        return cmd

    def run_scan(self, cmd):
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=600)
            if result.returncode == 0:
                self.results['output'] = result.stdout
                self.results['open_ports'] = [l for l in result.stdout.split('\n') if '/tcp' in l or '/udp' in l]
                return self.results
            else:
                print(f"Nmap error: {result.stderr}")
                return None
        except subprocess.TimeoutExpired:
            print("Nmap timed out.")
            return None

    def run(self):
        self.educate_anonymity()
        scan_flags = self.prompt_scan_type()
        evasion_flags = self.prompt_evasion()
        cmd = self.build_command(scan_flags, evasion_flags)
        print(f"Running: {cmd}")
        return self.run_scan(cmd)
