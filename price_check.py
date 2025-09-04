from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv
from datetime import datetime
import os
os.makedirs("data", exist_ok=True)
def track_price(url, target_price):
    driver = webdriver.Chrome()
    driver.get(url)
    try:
        price_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "a-price-whole"))
        )
        price_text = price_element.text.replace(",", "")
        current_price = int(price_text)
        if current_price < target_price:
            print(f"💰 Price dropped! Current: {current_price}, Target: {target_price}")
        else:
            print(f"Still {current_price}, waiting...")

        with open("data/price_log.csv", "a", newline="") as file:
            writer = csv.writer(file)
            if file.tell() == 0:
                writer.writerow(["Date", "Price"])
            writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), current_price])
    except Exception as e:
        print("Error scraping price:", e)
    finally:
        driver.quit()
url = "https://www.amazon.eg/-/en/Apple-iPhone-Pro-Max-256/dp/B0DGHR9VG2"
target_price = 80000
track_price(url, target_price)