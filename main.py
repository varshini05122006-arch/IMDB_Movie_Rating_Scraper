from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Open Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open IMDb Top 250 page
driver.get("https://www.imdb.com/chart/top/")

# Wait for page to load
time.sleep(10)

# Get all movie titles
titles = driver.find_elements(By.CSS_SELECTOR, "h3.ipc-title__text")

print("Top 3 Movies:")

count = 0

for title in titles:
    text = title.text

    if text.startswith(("1.", "2.", "3.")):
        print(text)
        count += 1

    if count == 3:
        break

# Close browser
driver.quit()
