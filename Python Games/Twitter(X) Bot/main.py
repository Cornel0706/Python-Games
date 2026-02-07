from selenium import webdriver
from selenium.webdriver.common.by import By
import time

PROMISED_DOWN = 150
PROMISED_UP = 10
CHROME_DRIVER_PATH = "C:/Development/chromedriver.exe"
TWITTER_EMAIL = "clauz.cornel@gmail.com"
TWITTER_PASSWORD  = "Cornel1234!"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

class InternetSpeedTwitterBot:
    def __init__(self):
        self.driver = webdriver.Chrome(options=chrome_options)
        self.upload = 0
        self.download = 0

    
    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/")
        accept_cookies = self.driver.find_element(By.ID, value="onetrust-accept-btn-handler")
        time.sleep(2)
        accept_cookies.click()

        time.sleep(2)

        go_button = self.driver.find_element(By.CLASS_NAME, value="start-text")
        go_button.click()

        time.sleep(60)

        download_speed = self.driver.find_element(By.CSS_SELECTOR, value=".result-data-large.number.result-data-value.download-speed")
        self.download = float(download_speed.text)
        upload_speed = self.driver.find_element(By.CSS_SELECTOR, value=".result-data-large.number.result-data-value.upload-speed")
        self.upload = float(upload_speed.text)
        print(f"Download speed: {self.download} Mbps")
        print(f"Upload speed: {self.upload} Mbps")
       

    def tweet_at_provider(self):
        self.driver.get("https://x.com/login")
        time.sleep(5)

        email_input = self.driver.find_element(By.NAME, value="text")
        email_input.send_keys(TWITTER_EMAIL)
        time.sleep(2)

        next_button = self.driver.find_element(By.XPATH, value='//*[@id="layers"]/div/div/div/div/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div/div/div/button[2]/div')
        next_button.click()
        time.sleep(5)

        password_input = self.driver.find_element(By.NAME, value="password")
        password_input.send_keys(TWITTER_PASSWORD)
        time.sleep(2)

        login_button = self.driver.find_element(By.CSS_SELECTOR, value='div[role="button"] span span')
        login_button.click()
        time.sleep(5)

        tweet_compose = self.driver.find_element(By.CSS_SELECTOR, value='div[aria-label="Tweet text"]')
        tweet = f"Hey Internet Provider, why is my internet speed {self.download}down/{self.upload}up when I pay for {PROMISED_DOWN}down/{PROMISED_UP}up?"
        tweet_compose.send_keys(tweet)
        time.sleep(2)

        tweet_button = self.driver.find_element(By.XPATH, value='//*[@id="layers"]/div/div/div/div/div/div/div[2]/div[2]/div/div/div[2]/div[3]/div/div/div[2]/div[3]/div/span/span')
        tweet_button.click()
        time.sleep(5)


bot = InternetSpeedTwitterBot()
bot.get_internet_speed()
if bot.download < PROMISED_DOWN or bot.upload < PROMISED_UP:
    bot.tweet_at_provider()
else:
    print("Internet speed is as promised.")
