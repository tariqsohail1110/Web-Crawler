# import requests as rq

# def web_Crawler(url):
#     headers = {
#         "User-Agent": "Mozilla/5.0 (Windows NT 11.0; Win64; x64) "
#                       "AppleWebKit/537.36 (KHTML, like Gecko) "
#                       "Chrome/120.0.0.0 Safari/537.36"
#     }
#     response = rq.get(url, headers= headers)
#     if response.status_code == 200:
#         print(response.status_code)
#         print(response.text)
#     else:
#         print("Failed to connect!")
    
# web_Crawler("https://www.geeksforgeeks.org/python/python-program-crawl-web-page-get-frequent-words/")

from links import link
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


options = Options()
options.add_experimental_option("detach", True)
service = Service("E:/Personal/Work/Important Folders/chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

# driver.set_window_size(1024, 768)
driver.maximize_window()
driver.get(link)
driver.implicitly_wait(20)

action = ActionChains(driver)
move = driver.find_element(By.LINK_TEXT, "Documentation")
action.move_to_element(move).click().perform()