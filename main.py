from links import link
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time


options = Options()
options.add_experimental_option("detach", True)
service = Service("E:/Personal/Work/Important Folders/chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

driver.maximize_window()
try:
    driver.get(link)
except Exception as e:
    print("URL not Found:", e)
driver.implicitly_wait(20)

try:
    action = ActionChains(driver)
    move = driver.find_element(By.LINK_TEXT, "Documentation")
    action.move_to_element(move).click().perform()
    driver.implicitly_wait(20)

    move = driver.find_element(By.LINK_TEXT, "Python")
    action.move_to_element(move).click().perform()
except Exception as e:
    print("Element not Found:", e)

try:
    page_height = driver.execute_script(
            "return Math.max(document.body.scrollHeight, document.body.offsetHeight, "
            "document.documentElement.clientHeight, document.documentElement.scrollHeight, "
            "document.documentElement.offsetHeight);"
        )

    while page_height > 0:
        driver.execute_script("window.scrollBy(0, 40000)")
        time.sleep(5)
        page_height -= 40000
except Exception as e:
    print("Scrolling Failed:", e)

finally:
    print("Crawling Completed")
    driver.quit()