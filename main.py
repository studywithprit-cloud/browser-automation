from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Function to automate browser actions
def browser_automation():
    # Set up the WebDriver (e.g., Chrome)
    driver = webdriver.Chrome()  # Make sure chromedriver is in your PATH

    try:
        # Open a website
        driver.get("https://example.com")

        # Maximize the browser window
        driver.maximize_window()

        # Wait for the page to load
        time.sleep(2)

        # Wait for an element to be clickable and click it
        link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.TAG_NAME, "a"))
        )
        link.click()

        # Wait for the new page to load
        time.sleep(2)

        # Go back to the previous page
        driver.back()

        # Find an input field and type text
        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "q"))
        )
        search_box.send_keys("Selenium automation")
        search_box.send_keys(Keys.RETURN)

        # Wait for the search results to load
        time.sleep(3)

        # Print the page title
        print("Page Title:", driver.title)

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Keep the browser open for debugging
        input("Press Enter to close the browser...")
        driver.quit()

# Main function
if __name__ == "__main__":
    browser_automation()