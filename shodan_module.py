import shodan

class ShodanModule:
    def __init__(self):
        self.api_key = None
        self.api = None
        self.results = {}

    def prompt_api_key(self):
        self.api_key = input("Shodan API key: ").strip()
        if not self.api_key:
            print("API key required.")
            return False
        self.api = shodan.Shodan(self.api_key)
        return True

    def test_api(self):
        try:
            self.api.info()
            return True
        except shodan.APIError as e:
            print(f"API error: {e}")
            return False

    def prompt_query(self):
        queries = {'1': 'ip:', '2': 'hostname:', '3': 'vuln:', '4': 'Custom'}
        for k, v in queries.items():
            print(f"{k}. {v}")
        choice = input("Query type: ").strip()
        if choice in queries and choice != '4':
            param = input(f"Enter {queries[choice]}: ").strip()
            return f"{queries[choice]}{param}"
        return input("Custom query: ").strip()

    def run_query(self, query):
        try:
            results = self.api.search(query)
            return {
                'total': results['total'],
                'matches': [{'ip': m['ip_str'], 'port': m['port'], 'data': m['data'][:200]} for m in results['matches'][:10]]
            }
        except shodan.APIError as e:
            print(f"Query error: {e}")
            return None

    def run(self):
        if not self.prompt_api_key() or not self.test_api():
            return None
        query = self.prompt_query()
        print(f"Shodan: {query}")
        return self.run_query(query)
