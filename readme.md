Website Automation Script (Selenium + Python)

OVERVIEW:
This Python script automates basic web navigation and scrolling actions using Selenium WebDriver.
It launches Chrome, navigates to a target website (defined in the link module), interacts with two specific links (“Documentation” and “Python”), and then performs a slow, step-by-step scroll through the page.

The automation is designed for demonstration and learning purposes — showing how Selenium’s ActionChains, element locating, and JavaScript execution can be combined to simulate user-like behavior.

FEATURES:
    - Opens Chrome using a custom WebDriver path.
    - Maximizes the browser window for better visibility.
    - Waits implicitly for page elements to load.
    - Uses ActionChains to hover and click on links by their visible text.
    - Scrolls the webpage gradually until the end using JavaScript.
    - Includes delays (time.sleep) to simulate human-like scrolling behavior.
    - Implements try-except blocks for exception handling and cleaner output.
    - Automatically closes the browser window once execution completes.

PREREQUISITES:
    - Python 3.8+
    - Google Chrome installed.
    - ChromeDriver compatible with your Chrome version.
    - Selenium 4+ installed (pip install selenium).

HOW IT WORKS:
    - Setup:
        - Initializes Chrome with a custom driver path.
        - Keeps the window open after execution via detach=True.

    - Navigation:
        - Opens the target website.
        - Waits for all elements to load using driver.implicitly_wait(20).

    - Interaction:
        - Locates the “Documentation” link by its visible text and clicks it.
        - Locates the “Python” link by its visible text and clicks it as well.

    - Scrolling:
        - Calculates total page height with JavaScript.
        - Repeatedly scrolls down 750 pixels every 20 seconds until the bottom of the page.
    
    - Completion:
        - Displays “Crawling Completed” in the console.
        - Closes the browser automatically with driver.quit().

NOTES:
    - The script assumes both “Documentation” and “Python” links exist on the loaded page.
    - If the elements aren’t visible or clickable, Selenium will raise an exception.
    - The time.sleep(20) delay can be adjusted to control scroll speed.
    - For production or large-scale automation, replace implicit waits and static sleeps with explicit waits for better        reliability.

DISCLAIMER:
    -This script is intended for educational and testing use only.
    - Automating interaction with websites without permission may violate their Terms of Service.
    - Always ensure compliance before running automation scripts.

TESTING LINK:
    - https://scrape.do/blog/selenium-web-scraping/