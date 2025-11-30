import json
from nmap_module import NmapModule
from google_dorks_module import GoogleDorksModule
from shodan_module import ShodanModule
from nikto_module import NiktoModule
from whatweb_module import WhatWebModule
from nse_module import NSEModule
from domain_enum_module import DomainEnumModule
from other_scans_module import OtherScansModule
from cve_ai_module import CVEAIModule

def main():
    results = {}
    use_proxychains = input("Enable global proxychains for anonymity? (y/n): ").lower() == 'y'
    if use_proxychains:
        print("Ensure proxychains is configured (e.g., /etc/proxychains.conf).")

    while True:
        print("\nBeast Recon Tool Menu:")
        print("1. Nmap Scan")
        print("2. Google Dorks")
        print("3. Shodan Query")
        print("4. Nikto Scan (auto-targets web ports from Nmap)")
        print("5. WhatWeb Scan")
        print("6. NSE Scripts")
        print("7. Domain/Subdomain Enumeration")
        print("8. Other Scans (Dir Brute, WHOIS, OSINT)")
        print("9. Run CVE AI Advice (on all results)")
        print("0. Exit & Export Results")
        choice = input("Choose: ").strip()

        try:
            if choice == '1':
                target = input("Target IP/Domain: ").strip()
                nmap_mod = NmapModule(target, use_proxychains)
                results['nmap'] = nmap_mod.run()
            elif choice == '2':
                query_term = input("Query term (e.g., site:example.com): ").strip()
                gd_mod = GoogleDorksModule(query_term, use_proxychains)
                results['google_dorks'] = gd_mod.run()
            elif choice == '3':
                shod_mod = ShodanModule()
                results['shodan'] = shod_mod.run()
            elif choice == '4':
                nik_mod = NiktoModule(results, use_proxychains)
                results['nikto'] = nik_mod.run()
            elif choice == '5':
                targets = input("Targets (comma-separated IPs/URLs): ").strip().split(',')
                ww_mod = WhatWebModule(targets, use_proxychains)
                results['whatweb'] = ww_mod.run()
            elif choice == '6':
                target = input("Target: ").strip()
                nse_mod = NSEModule(target, use_proxychains)
                results['nse'] = nse_mod.run()
            elif choice == '7':
                domain = input("Domain: ").strip()
                de_mod = DomainEnumModule(domain, use_proxychains)
                results['domain_enum'] = de_mod.run()
            elif choice == '8':
                target = input("Target (IP/URL): ").strip()
                os_mod = OtherScansModule(target, use_proxychains)
                results['other_scans'] = os_mod.run()
            elif choice == '9':
                cve_mod = CVEAIModule()
                results['cve_advice'] = cve_mod.run(results)
                print("CVE Advice:", results['cve_advice'])
            elif choice == '0':
                with open('recon_results.json', 'w') as f:
                    json.dump(results, f, indent=4)
                print("Results exported to recon_results.json")
                break
            else:
                print("Invalid choice.")
        except Exception as e:
            print(f"Error in module: {e}")

if __name__ == "__main__":
    main()
