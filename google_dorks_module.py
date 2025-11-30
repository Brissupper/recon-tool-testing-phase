import selenium.webdriver as webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

class GoogleDorksModule:
    def __init__(self, query_term, use_proxychains=False):
        self.query_term = query_term
        self.use_proxychains = use_proxychains
        self.results = []
        self.dorks = self.load_dorks()

    def load_dorks(self):
        # Extensive list (truncated for brevity; add 500+ from repos)
        return {
            "File Types": ['intitle:"index of" filetype:log', 'inurl:"/wp-content/uploads/" filetype:sql'],
            "Login Pages": ['inurl:login filetype:php', 'intitle:"admin login"'],
            "Vulnerabilities": ['inurl:"php?id="', 'inurl:".php?cat="'],
            "Directories": ['intitle:"index of /"', 'inurl:"/backup/"'],
            "Sensitive Files": ['filetype:env "DB_PASSWORD"', 'inurl:".git/config"'],
            "Email & Personal": ['inurl:contact "@gmail.com"', 'filetype:csv inurl:"/export/"']
        }

    def prompt_dork_category(self):
        for i, cat in enumerate(self.dorks.keys(), 1):
            print(f"{i}. {cat}")
        print(f"{len(self.dorks)+1}. Custom")
        choice = input("Category: ").strip()
        if choice.isdigit() and int(choice) <= len(self.dorks):
            cat = list(self.dorks.keys())[int(choice)-1]
            return self.dorks[cat][0]  # Default first
        return input("Custom dork: ").strip()

    def search_with_selenium(self, dork):
        options = Options()
        options.add_argument("--headless")
        driver = webdriver.Chrome(options=options)
        query = f"https://www.google.com/search?q={dork.replace(' ', '+')}"
        driver.get(query)
        try:
            captcha = driver.find_element(By.ID, "captcha-form")
            print("CAPTCHA: Solve in browser and press Enter.")
            input()
        except:
            pass
        results = driver.find_elements(By.CSS_SELECTOR, "h3")[:10]
        self.results = [{"title": r.text, "url": r.find_element(By.XPATH, "..").get_attribute("href")} for r in results]
        driver.quit()
        return self.results

    def run(self):
        dork = self.prompt_dork_category()
        full_dork = f"{dork} {self.query_term}" if self.query_term else dork
        print(f"Searching: {full_dork}")
        return self.search_with_selenium(full_dork)
