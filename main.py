"""Exercise a local search form in a fresh Selenium session."""
import argparse
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def search(driver, query):
    driver.get(Path(__file__).with_name("fixture.html").as_uri())
    field = driver.find_element(By.ID, "query")
    field.clear()
    field.send_keys(query)
    driver.find_element(By.TAG_NAME, "button").click()
    def result(browser):
        text = browser.find_element(By.ID, "result").text
        return text if text and text != "Ready" else False
    return WebDriverWait(driver, 8).until(result)


def search_many(queries, visible=False):
    options = webdriver.ChromeOptions()
    if not visible:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1024,768")
    with webdriver.Chrome(options=options) as driver:
        driver.set_page_load_timeout(15)
        return [search(driver, query) for query in queries]


def browser_automation(query="moon", visible=False):
    return search_many([query], visible)[0]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("queries", nargs="*", default=["moon"])
    parser.add_argument("--visible", action="store_true")
    args = parser.parse_args()
    for query, result in zip(args.queries, search_many(args.queries, args.visible)):
        print(result if len(args.queries) == 1 else f"{query!r} -> {result}")
