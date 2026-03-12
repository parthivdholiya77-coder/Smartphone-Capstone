from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
import time

s = Service("C:/Users/parth/OneDrive/Desktop/DSMP Task/DSMP Paid/11-Advanced Web Scraping using Selenium/chromedriver.exe")
driver = webdriver.Chrome(service=s)

driver.get("https://www.smartprix.com/mobiles/smartphone-type")
time.sleep(3)

last_height = 0

while True:
    # Scroll to bottom
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    # Try clicking "Load More" button using a more reliable selector
    try:
        load_more = WebDriverWait(driver, 3).until(               
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div.load-more, button.load-more, [class*='load-more']"))
        )
        driver.execute_script("arguments[0].click();", load_more)
        print("Clicked Load More...")
        time.sleep(2) 
    except TimeoutException:
        clicked_load_more = False  # Button not found

    # Check new height 
    new_height = driver.execute_script("return document.body.scrollHeight")

    # Only break if height didn't change
    if new_height == last_height:
        print("No more data. Finished scrolling.")
        break

    last_height = new_height

# Save HTML
html = driver.page_source
with open('smartphones.html', 'w', encoding='utf-8') as f:
    f.write(html)

input("Press Enter to exit...")
driver.quit()