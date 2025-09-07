# import os
# import re
# import ssl
# import smtplib
# import datetime as dt
# from email.mime.text import MIMEText
# from email.utils import formatdate

# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager


# # -------------------- CONFIG: edit these --------------------
# TARGET_URL = "https://example.com"  # The page to scrape
# CSS_SELECTOR = "h1"                 # The element containing your text
# EXTRACT_FIRST_SENTENCE_ONLY = True  # Set False to send full element text
# # ------------------------------------------------------------


# def get_browser(headless: bool = True) -> webdriver.Chrome:
#     """Spin up a Chrome WebDriver with sensible defaults."""
#     chrome_options = webdriver.ChromeOptions()
#     if headless:
#         chrome_options.add_argument("--headless=new")
#     chrome_options.add_argument("--no-sandbox")
#     chrome_options.add_argument("--disable-dev-shm-usage")
#     chrome_options.add_argument("--window-size=1280,800")
#     chrome_options.add_argument("--disable-gpu")
#     chrome_prefs = {"profile.default_content_setting_values.images": 2}  # faster: don't load images
#     chrome_options.add_experimental_option("prefs", chrome_prefs)

#     driver = webdriver.Chrome(
#         service=Service(ChromeDriverManager().install()),
#         options=chrome_options
#     )
#     return driver


# def extract_text(url: str, selector: str, timeout: int = 20) -> str:
#     """Open the URL, wait for the element, and return its text."""
#     driver = get_browser(headless=True)
#     try:
#         driver.get(url)
#         wait = WebDriverWait(driver, timeout)
#         elem = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, selector)))
#         text = (elem.text or "").strip()
#         if not text:
#             raise RuntimeError(f"Element located but empty: {selector}")
#         return text
#     finally:
#         driver.quit()


# def first_sentence(text: str) -> str:
#     """
#     Extract a 'sentence' heuristically. Handles periods, question marks, exclamations.
#     Keeps inline abbreviations like 'U.S.' reasonably well.
#     """
#     # Split on sentence end punctuation followed by whitespace/cap letter or end of string.
#     # This is a simple heuristic; use spaCy for heavier-duty NLP if needed.
#     pieces = re.split(r'(?<=[.!?])\s+(?=[A-Z"\'])', text.strip())
#     return pieces[0].strip() if pieces else text.strip()


# def send_gmail_smtp(
#     body: str,
#     subject: str,
#     from_addr: str,
#     to_addr: str,
#     app_password: str
# ) -> None:
#     """Send a plain-text email via Gmail SMTP using an app password."""
#     msg = MIMEText(body, _charset="utf-8")
#     msg["Subject"] = subject
#     msg["From"] = from_addr
#     msg["To"] = to_addr
#     msg["Date"] = formatdate(localtime=True)

#     context = ssl.create_default_context()
#     with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
#         server.login(from_addr, app_password)
#         server.sendmail(from_addr, [to_addr], msg.as_string())


# def main():
#     # Read secrets from environment variables (recommended)
#     FROM_EMAIL = os.environ.get("GMAIL_FROM")  # your Gmail address
#     APP_PASSWORD = os.environ.get("GMAIL_APP_PASSWORD")  # your Gmail app password
#     TO_EMAIL = os.environ.get("GMAIL_TO")  # recipient (can be same as FROM_EMAIL)

#     missing = [k for k, v in {
#         "GMAIL_FROM": FROM_EMAIL,
#         "GMAIL_APP_PASSWORD": APP_PASSWORD,
#         "GMAIL_TO": TO_EMAIL
#     }.items() if not v]
#     if missing:
#         raise SystemExit(
#             f"Missing required environment variables: {', '.join(missing)}\n"
#             "Set them like:\n"
#             "  export GMAIL_FROM='you@gmail.com'\n"
#             "  export GMAIL_APP_PASSWORD='your_app_password'\n"
#             "  export GMAIL_TO='recipient@gmail.com'\n"
#         )

#     # 1) Scrape
#     text = extract_text(TARGET_URL, CSS_SELECTOR)

#     # 2) Maybe reduce to the first sentence
#     if EXTRACT_FIRST_SENTENCE_ONLY:
#         extracted = first_sentence(text)
#     else:
#         extracted = text

#     # 3) Email
#     now = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
#     subject = f"Extracted sentence from {TARGET_URL} @ {now}"
#     body = f"Source: {TARGET_URL}\nSelector: {CSS_SELECTOR}\n\nExtracted:\n{extracted}"

#     send_gmail_smtp(
#         body=body,
#         subject=subject,
#         from_addr=FROM_EMAIL,
#         to_addr=TO_EMAIL,
#         app_password=APP_PASSWORD
#     )
#     print("✅ Email sent.")


# if __name__ == "__main__":
#     main()

# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from webdriver_manager.chrome import ChromeDriverManager

# # Start Chrome driver
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# driver.get("https://www.google.com/")

# # Search
# search_box = driver.find_element(By.NAME, "q")
# search_box.send_keys("current updates on renewable energy")
# search_box.send_keys(Keys.RETURN)

# # Wait for results
# WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, "search")))

# # Get all h3s inside results; then for each h3, get its ancestor <a>
# h3s = driver.find_elements(By.CSS_SELECTOR, "div#search h3")

# links = []
# for h3 in h3s:
#     try:
#         a = h3.find_element(By.XPATH, "./ancestor::a")
#         title = (h3.text or "").strip()
#         href = a.get_attribute("href")
#         if title and href:
#             links.append((title, href, a))
#     except Exception:
#         pass  # skip odd blocks (ads, people-also-ask, etc.)

# # Print the list
# print("🔗 Search Results:")
# for i, (title, href, _) in enumerate(links, 1):
#     print(f"{i}. {title} -> {href}")

# # Click the first result (change idx to click another)
# if links:
#     idx_to_click = 0  # 0-based index; set to 1 for the second link, etc.
#     link_element = links[idx_to_click][2]  # the <a> WebElement
#     WebDriverWait(driver, 10).until(EC.element_to_be_clickable(link_element))
#     link_element.click()
#     print(f"\n✅ Clicked: {links[idx_to_click][0]}")
#     print("Now on:", driver.title)
# else:
#     print("No standard results found.")

# # driver.quit()  # uncomment when you're done
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import time, os
from pathlib import Path
import yagmail

ET_URL      = "https://economictimes.indiatimes.com/industry/renewables?from=mdr"
ET_ENERGY   = "https://energy.economictimes.indiatimes.com/news/Renewable"
RW_URL      = "https://renewablewatch.in/category/news/"

# ---------- Selenium helpers ----------
def get_driver(headless=True):
    opts = webdriver.ChromeOptions()
    if headless:
        opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--window-size=1366,1000")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--disable-blink-features=AutomationControlled")
    opts.add_argument("--lang=en-US,en")
    opts.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
    return webdriver.Chrome(service=Service(r"D:\\download-cdrive\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe"), options=opts)

# ChromeDriverManager().install()

def gentle_scroll(driver, steps=6, pause=0.8):
    last = 0
    for _ in range(steps):
        driver.execute_script("window.scrollBy(0, document.body.scrollHeight/3);")
        time.sleep(pause)
        new = driver.execute_script("return window.pageYOffset;")
        if new == last:
            break
        last = new

def click_if_present(driver, by, selector):
    try:
        el = WebDriverWait(driver, 4).until(EC.element_to_be_clickable((by, selector)))
        el.click()
        return True
    except Exception:
        return False

def try_click_consent(driver):
    candidates = [
        (By.CSS_SELECTOR, "#onetrust-accept-btn-handler"),
        (By.CSS_SELECTOR, "button[aria-label='Accept all']"),
        (By.XPATH, "//button[normalize-space()='Accept']"),
        (By.XPATH, "//button[contains(., 'Accept All') or contains(., 'I Agree') or contains(., 'Got it')]"),
    ]
    for by, sel in candidates:
        if click_if_present(driver, by, sel):
            return True

    iframes = driver.find_elements(By.CSS_SELECTOR, "iframe")
    for f in iframes:
        try:
            title = (f.get_attribute("title") or "") + " " + (f.get_attribute("src") or "")
            if any(k in title.lower() for k in ["consent", "privacy", "sp_message", "onetrust"]):
                driver.switch_to.frame(f)
                for by, sel in candidates:
                    if click_if_present(driver, by, sel):
                        driver.switch_to.default_content()
                        return True
                driver.switch_to.default_content()
        finally:
            try: driver.switch_to.default_content()
            except: pass
    return False

def wait_for_any_selector(driver, selectors, timeout=20):
    end = time.time() + timeout
    while time.time() < end:
        for sel in selectors:
            if driver.find_elements(By.CSS_SELECTOR, sel):
                return sel
        time.sleep(0.5)
    raise TimeoutException(f"None of the selectors appeared: {selectors}")

def extract_anchors(driver, css_selector, max_items=12):
    anchors = driver.find_elements(By.CSS_SELECTOR, css_selector)
    out, seen = [], set()
    for a in anchors:
        try:
            t = (a.text or "").strip()
            href = a.get_attribute("href")
            if t and href and href not in seen:
                out.append((t, href))
                seen.add(href)
                if len(out) >= max_items:
                    break
        except Exception:
            pass
    return out

# ---------- Site scrapers ----------
def scrape_et(headless=True, max_items=12):
    driver = get_driver(headless)
    try:
        driver.get(ET_URL)
        time.sleep(2); try_click_consent(driver)
        gentle_scroll(driver, steps=3, pause=0.6)
        selectors = ["div.eachStory h3 a", "div.story h3 a", "article h2 a", "section h3 a", "h2 a[href*='/industry/renewables']"]
        sel = wait_for_any_selector(driver, selectors, timeout=25)
        gentle_scroll(driver)
        data = extract_anchors(driver, sel, max_items=max_items)
        if not data:
            for alt in selectors:
                data = extract_anchors(driver, alt, max_items=max_items)
                if data: break
        return data
    finally:
        driver.quit()

def scrape_et_energy(headless=True, max_items=12):
    driver = get_driver(headless)
    try:
        driver.get(ET_ENERGY)
        time.sleep(2); try_click_consent(driver)
        gentle_scroll(driver, steps=3, pause=0.6)
        selectors = ["div.eachStory h3 a", "article h2 a", "section h3 a", "h2 a[href*='/renewable/']"]
        sel = wait_for_any_selector(driver, selectors, timeout=25)
        gentle_scroll(driver)
        data = extract_anchors(driver, sel, max_items=max_items)
        if not data:
            for alt in selectors:
                data = extract_anchors(driver, alt, max_items=max_items)
                if data: break
        return data
    finally:
        driver.quit()

def scrape_rw(headless=True, max_items=12):
    driver = get_driver(headless)
    try:
        driver.get(RW_URL)
        time.sleep(1); try_click_consent(driver)
        gentle_scroll(driver, steps=4, pause=0.7)
        selectors = ["h3.entry-title a", "div.td-module-thumb a[rel='bookmark']", "h3 a[href*='/category/news/']"]
        sel = wait_for_any_selector(driver, selectors, timeout=20)
        gentle_scroll(driver)
        data = extract_anchors(driver, sel, max_items=max_items)
        if not data:
            for alt in selectors:
                data = extract_anchors(driver, alt, max_items=max_items)
                if data: break
        return data
    finally:
        driver.quit()

# ---------- Email formatting ----------
def format_bullets(sections):
    """
    sections = [
        ("Section Title", [(title, href), ...]),
        ...
    ]
    Returns (text_body, html_body)
    """
    text_lines = []
    html_parts = []
    for section_title, items in sections:
        text_lines.append(section_title)
        for t, h in items:
            text_lines.append(f"• {t} – {h}")
        text_lines.append("")  # blank line

        lis = "\n".join([f"<li><a href='{h}'>{t}</a></li>" for t, h in items])
        html_parts.append(f"<h3>{section_title}</h3>\n<ul>\n{lis}\n</ul>")

    return "\n".join(text_lines), "\n".join(html_parts)

def run_latest_email(sections, to_email, from_email, app_password):
    text_body, html_body = format_bullets(sections)
    yag = yagmail.SMTP(user=from_email, password=app_password)
    yag.send(
        to=to_email,
        subject="Latest Renewable Energy News",
        contents=[text_body, yagmail.inline(html_body)]
    )
    print("✅ Summary Email Sent")

# ---------- Main ----------
if __name__ == "__main__":
    et         = scrape_et(headless=True, max_items=12)
    et_energy  = scrape_et_energy(headless=True, max_items=12)
    rw         = scrape_rw(headless=True, max_items=12)

    sections = [
        ("Economic Times – Industry Renewables", et),
        ("Economic Times Energy – Renewables", et_energy),
        ("Renewable Watch – News", rw),
    ]

    FROM_EMAIL   = os.environ.get()
    TO_EMAIL     = os.environ.get()
    # Gmail App Password (NOT your login pw)

    if not APP_PASSWORD:
        raise SystemExit("Missing GMAIL_APP_PASSWORD env var. Set your Gmail App Password first.")

    run_latest_email(sections, TO_EMAIL, FROM_EMAIL, APP_PASSWORD)
