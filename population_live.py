import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager

URL = "https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live"

# Correct XPath for the live counter
POP_XPATH = "//div[@class='counter-ticker is-size-2-mobile']"
def main():
    # Setup Chrome
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        driver.get(URL)

        # Wait for population counter to appear
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, POP_XPATH))
        )

        print("Press Ctrl+C to stop...\n")
        while True:
            try:
                # Collect all <span> parts of the counter and join them
                elements = driver.find_elements(By.XPATH, POP_XPATH)
                population = "".join([el.text for el in elements if el.text.strip()])
                print(f"🌍 Current World Population: {population}", end="\r", flush=True)
                time.sleep(1)
            except Exception:
                print("\n⚠️ Could not read population text, retrying...")
                time.sleep(2)

    except TimeoutException:
        print("❌ Population counter not found on page.")
    except KeyboardInterrupt:
        print("\nStopped by user (Ctrl+C).")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
