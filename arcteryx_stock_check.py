from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from twilio.rest import Client
import time
from dotenv import load_dotenv
import os

load_dotenv()

ACCOUNT_SID = os.getenv("ACCOUNT_SID")
AUTH_TOKEN = os.getenv("AUTH_TOKEN")
TWILIO_NUMBER = os.getenv("TWILIO_NUMBER")      
MY_NUMBER = os.getenv("MY_NUMBER")      

def notify(msg: str) -> None:
    client = Client(ACCOUNT_SID, AUTH_TOKEN)
    client.messages.create(
        body=msg,
        from_=TWILIO_NUMBER,
        to=MY_NUMBER,
    )

options = Options()
options.add_experimental_option("detach", True)
#options.add_argument("--headless=new")

browser = webdriver.Chrome(options=options)
wait = WebDriverWait(browser, 15)

browser.get("https://arcteryx.com/ca/en/shop/bird-head-toque")

closeCookies = wait.until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "button.banner-close-button")
    )
)
ActionChains(browser)\
    .click(closeCookies) \
    .perform()

time.sleep(1)

colourButton = wait.until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "button[data-colour-value='Bliss / Arctic Silk']")
    )
)
ActionChains(browser)\
    .click(colourButton) \
    .perform()

addToCart = " "
try:
    addToCart = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "button.pdp--add-to-cart-button")
        )
    )
    notify("The Arc'teryx product you want is in stock! Go to:\nhttps://arcteryx.com/ca/en/shop/bird-head-toque")

except:
    print("product not in stock")