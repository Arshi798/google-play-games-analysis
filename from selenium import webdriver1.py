from selenium import webdriver #برای کنترل مرورگر
from selenium.webdriver.chrome.service import Service #برای راه اندازی chromdrive
from selenium.webdriver.chrome.options import Options #برای تنظمات خود کروم
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import re
import time
import json


def scrape_game(driver, url): # تابع استخراج اطلاعات هر بازی 
    driver.get(url) #دریافت داده از لینک
    WebDriverWait(driver, 8).until(EC.presence_of_element_located((By.TAG_NAME, "h1")))  #زمان توقف

    try:
        title = driver.find_element(By.TAG_NAME, "h1").text #عنوان بازی
    except:
        title = None

    try:
        genre = driver.find_element(By.CSS_SELECTOR, "a[itemprop='genre']").text # ژانر بازی
    except:
        try:
            genre = driver.find_element(By.CSS_SELECTOR, "a[href*='category']").text
        except:
            genre = None

    try:
        rating = driver.find_element(By.CSS_SELECTOR, "div[aria-label*='stars']").get_attribute("aria-label") #امتیاز بازی
    except:
        try:
            rating = driver.find_element(By.CSS_SELECTOR, "div[role='img'][aria-label*='Rated']").get_attribute("aria-label")
        except:
            rating = None

    rating_count = None  # تعداد رأی‌ها
    try:
        spans = driver.find_elements(By.CSS_SELECTOR, "span, div") 
        for s in spans:
            txt = s.text.strip()
            if "reviews" in txt.lower() or "ratings" in txt.lower():
                rating_count = txt
                break
    except:
        rating_count = None

    downloads = None #  تعداد دانلودها
    try:
        divs = driver.find_elements(By.CSS_SELECTOR, "div.C1M70")
        for div in divs:
            txt = div.text.strip()
            if txt.endswith("+") and any(x in txt for x in ["K", "M", "B"]):
                downloads = txt
                break
    except:
        downloads = None

    try:
        description = driver.find_element(By.CSS_SELECTOR, "div[itemprop='description']").text #توضیحات بازی
    except:
        try:
            description = driver.find_element(By.XPATH, "//div[@aria-label='About this game']/following-sibling::div").text
        except:
            description = None

    return {
        "title": title,
        "genre": genre,
        "downloads": downloads,
        "rating": rating,
        "rating_count": rating_count,
        "description": description,
        "url": url
    }

# ---------------------- تنظیمات مرورگر ----------------------
chromedriver_path = r"D:\chromedriver-win64\chromedriver-win64\chromedriver.exe"
options = Options() #نمونه سازی از این کلاس
options.add_argument('--headless=new')           
options.add_argument('--disable-gpu')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--disable-extensions')
options.add_argument('--disable-notifications')
options.add_argument('--lang=en-US')
options.add_argument('--blink-settings=imagesEnabled=false')  # جلوگیری از لود عکس‌ها
options.page_load_strategy = 'eager'               # فقط تا آماده شدن DOM صبر کن

service = Service(executable_path=chromedriver_path) #ساخت یه نمونه از این کلاس و اتصالش به کروم درایور
driver = webdriver.Chrome(options=options, service=service) # مرورگر رو با استفاده از این دو متغیر راه اندازی میکنیم

# ---------------------- مرحله 1: جمع‌آوری لینک‌های بازی‌ها ----------------------
game_links = []  # لیست  برای نکهداری لینک‌ها
url = "https://play.google.com/store/games" #لینک اصلی برای گرفتن اطلاعات
driver.get(url)
WebDriverWait(driver, 8).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
anchors = driver.find_elements(By.XPATH, "//a[contains(@href,'/store/apps/details')]")  # پیدا کردن همه لینک‌های صفحه

for a in anchors:
    link = a.get_attribute("href")
    if link and '/store/apps/details' in link:
        game_links.append(link) #اضافه کردن به اون لیست خالیه

game_links = list(dict.fromkeys(game_links)) # حذف لینک‌های تکراری
print(f" تعداد لینک‌های بازی‌های Top Free: {len(game_links)}")

# ---------------------- مرحله 2: خزش جزئیات هر بازی ----------------------
results = []  # برای ذخیره اطلاعات نهایی
for i, url in enumerate(game_links, start=1):
    try:
        data = scrape_game(driver, url)
        results.append(data)
        print(f"[{i}]  {data.get('title') or 'بدون عنوان'}")
        time.sleep(0.3)  # کمی تاخیر برای جلوگیری از بلاک‌شدن
    except Exception as e:
        print(f"[{i}]  خطا در خزش {url}: {e}")
        continue

# ---------------------- مرحله 3: ذخیره در فایل ----------------------
with open("games_sample.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(" فایل games_sample.json ذخیره شد.")
driver.quit()
