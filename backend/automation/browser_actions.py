import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class BrowserActions:
    def __init__(self):
        # Defaulting to Chrome
        self.driver = None
        
    def _init_driver(self):
        if not self.driver:
            options = webdriver.ChromeOptions()
            options.add_experimental_option("detach", True)
            self.driver = webdriver.Chrome(options=options)

    def search_google(self, query):
        self._init_driver()
        self.driver.get("https://www.google.com")
        time.sleep(1)
        try:
            search_box = self.driver.find_element(By.NAME, "q")
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            print(f"Searched Google for {query}")
        except Exception as e:
            print(f"Could not perform search: {e}")

    def apply_for_internships(self):
        # Demo simulation for Internshala
        self._init_driver()
        self.driver.get("https://internshala.com/")
        print("Navigated to Internshala")
        time.sleep(2)
        # We simulate the process for the hackathon
        try:
            search = self.driver.find_element(By.XPATH, "//input[@placeholder='What are you looking for?']")
            if search:
                search.send_keys("AI Internships")
                search.send_keys(Keys.RETURN)
        except:
            print("Search bar not immediately interactable or changed, displaying homepage.")
