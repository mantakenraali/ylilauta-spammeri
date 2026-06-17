import random
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

# Konffit eli tekstien ja kuvien kansiot, lauta, postausväli tunneissa
TEXT_FOLDER = "kopiopastat"
IMAGE_DIR = "kuvat"
BOARD = "satunnainen"
POST_EVERY_HOURS = 1

# Tekstitiedoston lataus
def load_random_full_text():
    txt_files = list(Path(TEXT_FOLDER).glob("*.txt"))
    chosen_file = random.choice(txt_files)
    with open(chosen_file, encoding="utf-8") as f:
        content = f.read().strip()
    print(f"Valittiin: {chosen_file.name} ({len(content)} merkkiä)")
    return content, chosen_file.name
# Kuvan lataus
def get_random_image():
    images = list(Path(IMAGE_DIR).glob("*.*"))
    if not images:
        raise FileNotFoundError("Kansiossa ei kuvia")
    return random.choice(images)
# Evästetiedostot cookies.txt-tiedostosta (Netscape-formaatti, Get Cookies.txt LOCALLY-lisäosalla saa aika kätevästi talteen selaimesta)
def load_ylilauta_cookies():
    cookies = []
    try:
        with open("cookies.txt", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"): continue
                parts = [p.strip() for p in line.split("\t")]
                if len(parts) >= 7 and "ylilauta.org" in parts[0]:
                    cookies.append({
                        "name": parts[5],
                        "value": parts[6],
                        "domain": ".ylilauta.org",
                        "path": parts[2],
                    })
    except:
        pass
    return cookies
# Postausfunktio alkaa
def post_to_ylilauta():
    text, filename = load_random_full_text()
    image = get_random_image()
# Chromiumin avaaminen ja postauksen luominen
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            viewport={"width": 1400, "height": 1000},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        )
        context.add_cookies(load_ylilauta_cookies())
        page = context.new_page()

        try:
            page.goto(f"https://ylilauta.org/{BOARD}/", wait_until="networkidle", timeout=60000)
            time.sleep(4)

            # Luo lanka
            page.get_by_role("button", name="Luo lanka").click(timeout=15000)
            time.sleep(5)

            # Teksti
            textarea = page.locator('textarea[name="message"]').filter(visible=True).first
            textarea.wait_for(state="visible", timeout=15000)
            textarea.fill(text)
            print("Postaus kirjoitettu")

            # Tarkempi paperiliitin (uuden langan lomakkeesta)
            print("Lisätään kuva...")
            file_button = page.locator('.post-form:not([hidden]) button.file-input, .thread-form button.file-input').first
            file_button.wait_for(state="visible", timeout=15000)
            file_button.click()
            time.sleep(2)

            # Lisää kuva
            page.locator('input[type="file"]').set_input_files(str(image))
            print("Kuva lisätty")
            time.sleep(6)

            # Lähetä
            page.locator('button[type="submit"]').nth(2).click()
            print(f"Lanka postattu {time.strftime('%H:%M:%S')} | {filename}")

            time.sleep(10)

        except Exception as e:
            print(f"Virhe: {e}")
            page.screenshot(path=f"virhe_{int(time.time())}.png")
            print("Screenshot tallennettu")
        finally:
            browser.close()

# Pääohjelma
if __name__ == "__main__":
    print("Ylilauta-spammeri\n")
    while True:
        post_to_ylilauta()
        delay = (POST_EVERY_HOURS * 3600) + random.randint(-300, 420)
        print(f"Seuraava postaus ≈ {delay//60} minuutin päästä...\n")
        time.sleep(delay)