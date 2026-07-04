from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os
import time


DOWNLOAD_FOLDER = os.path.join(os.getcwd(), "downloads")
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


def download_pdf(url):

    options = webdriver.ChromeOptions()

    prefs = {
        "download.default_directory": DOWNLOAD_FOLDER,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "plugins.always_open_pdf_externally": True
    }

    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    try:

        print("Downloading PDF...")

        driver.get(url)

        time.sleep(8)

        print("✅ PDF Downloaded Successfully")

    except Exception as e:

        print("❌ PDF Download Error")
        print(e)

    finally:

        driver.quit()


if __name__ == "__main__":

    download_pdf(
        "https://kpsc.kar.nic.in/E_Payment_PO's_in_Karnataka.pdf"
    )