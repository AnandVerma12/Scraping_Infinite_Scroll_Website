from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

s = Service("C:/Users/HP/Downloads/selenium/chromedriver-win32/chromedriver.exe")

driver = webdriver.Chrome(service=s)
url = "https://www.nike.com/in/w/mens-shoes-nik1zy7ok"
driver.get(url)
time.sleep(4)
height = driver.execute_script("return document.body.scrollHeight")

while True:
    driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
    time.sleep(2)
    new_height = driver.execute_script("return document.body.scrollHeight")
    if height == new_height:
        break
    height = new_height
