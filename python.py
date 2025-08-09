import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re

options = uc.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--start-maximized")


def parse_cookie_number(text):
    """Convert cookie count text to integer"""
    match = re.search(r'[\d,]+', text.replace(',', ''))
    return int(match.group()) if match else 0


def parse_price(price_text):
    """Convert price text to integer with better handling"""
    price_text = price_text.lower().replace(',', '')
    multipliers = {
        'thousand': 1e3,
        'million': 1e6,
        'billion': 1e9,
        'trillion': 1e12,
        'quadrillion': 1e15,
        'quintillion': 1e18,
        'sextillion': 1e21,
        'septillion': 1e24
    }

    # Extract number and unit
    parts = re.split(r'[\s-]', price_text)
    number = float(parts[0])

    if len(parts) > 1 and parts[1] in multipliers:
        return int(number * multipliers[parts[1]])
    return int(number)


def get_affordable_products(driver):
    """Improved version with stale element handling"""
    try:
        cookie_text = WebDriverWait(driver, 3).until(
            EC.presence_of_element_located((By.ID, "cookies"))
        ).text.split('\n')[0]
        current_cookies = parse_cookie_number(cookie_text)

        products_dict = {}
        products = WebDriverWait(driver, 3).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "#products .product.unlocked.enabled"))
        )

        for product in products:
            try:
                name = product.find_element(By.CLASS_NAME, "productName").text
                price_text = product.find_element(By.CLASS_NAME, "price").text
                price = parse_price(price_text)

                if price <= current_cookies:
                    products_dict[price] = (product, name)
            except:
                continue

        return products_dict
    except:
        return {}


def buy_most_expensive_affordable(driver):
    """Safer purchasing with element refresh"""
    affordable = get_affordable_products(driver)
    if not affordable:
        print("No affordable upgrades available")
        return False

    max_price = max(affordable.keys())
    product_element, product_name = affordable[max_price]

    try:
        # Re-find element right before clicking to avoid staleness
        product_id = product_element.get_attribute("id")
        fresh_element = WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable((By.ID, product_id)))
        fresh_element.click()
        print(f"Purchased {product_name} for {max_price} cookies")
        time.sleep(0.5)  # Let the game process the purchase
        return True
    except Exception as e:
        print(f"Failed to purchase {product_name}: {str(e)[:100]}...")
        return False


def main():
    driver = uc.Chrome(options=options, use_subprocess=True)
    try:
        driver.get("https://orteil.dashnet.org/cookieclicker/")
        time.sleep(10)  # Cloudflare wait

        if "verify" not in driver.current_url:
            WebDriverWait(driver, 20).until(
                EC.element_to_be_clickable((By.ID, "langSelect-EN"))).click()

            while True:
                # Clicking phase (5 seconds)
                start_time = time.time()
                cookie = driver.find_element(By.ID, "bigCookie")
                while time.time() - start_time < 5:
                    try:
                        cookie.click()
                        time.sleep(0.01)
                    except:
                        cookie = driver.find_element(By.ID, "bigCookie")  # Refresh element

                # Purchasing phase
                buy_most_expensive_affordable(driver)

    except Exception as e:
        print(f"Fatal error: {str(e)[:200]}")
        driver.save_screenshot("error.png")
    finally:
        input("Press Enter to quit...")
        driver.quit()


if __name__ == "__main__":
    main()