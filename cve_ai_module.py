import requests
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle
import os
import re

class CVEAIModule:
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.train_model()

    def train_model(self):
        """Train or load a pre-trained model on CVE summaries to classify vulnerability severity."""
        model_file = 'cve_model.pkl'
        if os.path.exists(model_file):
            try:
                with open(model_file, 'rb') as f:
                    self.model, self.vectorizer = pickle.load(f)
                print("Loaded pre-trained CVE model.")
            except (pickle.UnpicklingError, EOFError):
                print("Model file corrupted; retraining...")
                os.remove(model_file)
                self._train_from_scratch(model_file)
        else:
            self._train_from_scratch(model_file)

    def _train_from_scratch(self, model_file):
        """Fetch CVE data and train the model."""
        print("Training CVE AI model (this may take a minute)...")
        try:
            # Fetch recent CVEs (adjust limit for more data)
            resp = requests.get('https://cve.circl.lu/api/last', params={'limit': 1000}, timeout=60)
            resp.raise_for_status()
            cves = resp.json()
            
            # Prepare data: summaries and severity labels (high if CVSS > 7, else low)
            summaries = []
            labels = []
            for cve in cves:
                if 'summary' in cve and cve['summary']:
                    summaries.append(cve['summary'])
                    cvss = cve.get('cvss', 0)
                    labels.append('high' if cvss > 7 else 'low')
            
            if not summaries:
                print("No CVE data fetched; using fallback.")
                return
            
            # Vectorize and train
            self.vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
            X = self.vectorizer.fit_transform(summaries)
            self.model = MultinomialNB()
            self.model.fit(X, labels)
            
            # Cache the model
            with open(model_file, 'wb') as f:
                pickle.dump((self.model, self.vectorizer), f)
            print("Model trained and saved.")
        except requests.RequestException as e:
            print(f"Failed to fetch CVE data: {e}")
        except Exception as e:
            print(f"Training error: {e}")

    def extract_cve_keywords(self, text):
        """Extract CVE IDs and vuln keywords from scan output."""
        cves = re.findall(r'CVE-\d{4}-\d{4,}', text, re.IGNORECASE)
        keywords = []
        if 'sql' in text.lower():
            keywords.append('SQL Injection')
        if 'xss' in text.lower():
            keywords.append('Cross-Site Scripting')
        if 'rce' in text.lower():
            keywords.append('Remote Code Execution')
        if 'lfi' in text.lower():
            keywords.append('Local File Inclusion')
        # Add more as needed
        return cves + keywords

    def suggest_attack(self, scan_output):
        """Analyze scan output and suggest attacks."""
        if not self.model or not self.vectorizer:
            return "AI model not available; manual review recommended."
        
        keywords = self.extract_cve_keywords(scan_output)
        if not keywords:
            return "No clear vulnerabilities detected; monitor for updates."
        
        # Predict severity based on output
        vec = self.vectorizer.transform([scan_output])
        pred = self.model.predict(vec)[0]
        
        suggestions = []
        if pred == 'high':
            if 'SQL' in str(keywords):
                suggestions.append("High-risk SQL vuln: Use sqlmap for injection (e.g., sqlmap -u <url> --dbs).")
            if 'XSS' in str(keywords):
                suggestions.append("High-risk XSS: Test with payloads like <script>alert(1)</script>; exploit with BeEF.")
            if 'RCE' in str(keywords):
                suggestions.append("High-risk RCE: Craft payload or use Metasploit (e.g., exploit/unix/webapp/php_exec).")
            else:
                suggestions.append("High-risk CVE: Search Exploit-DB or use Metasploit for matching exploit.")
        else:
            suggestions.append("Low-risk: Patch the vuln or implement WAF; no immediate exploit needed.")
        
        return ' '.join(suggestions)

    def run(self, scan_results):
        """Process all scan results and provide attack advice."""
        advice = []
        for module_name, module_data in scan_results.items():
            if isinstance(module_data, dict):
                for key, output in module_data.items():
                    if isinstance(output, str) and ('vuln' in output.lower() or 'cve' in output.lower()):
                        suggestion = self.suggest_attack(output)
                        advice.append(f"{module_name} ({key}): {suggestion}")
        return {'attack_advice': advice}
