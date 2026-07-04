import os
import requests

# ==========================================================
# DOWNLOAD FOLDER
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DOWNLOAD_FOLDER = os.path.join(BASE_DIR, "downloads")

os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


# ==========================================================
# DOWNLOAD PDF
# ==========================================================

def download_pdf(url):

    try:

        filename = url.split("/")[-1]

        filepath = os.path.join(DOWNLOAD_FOLDER, filename)

        print("Downloading PDF...")

        response = requests.get(url, timeout=60)

        response.raise_for_status()

        with open(filepath, "wb") as f:
            f.write(response.content)

        print("✅ PDF Downloaded Successfully")
        print(filepath)

        return filepath

    except Exception as e:

        print("❌ PDF Download Error")
        print(e)

        return None


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    download_pdf(
        "https://kpsc.kar.nic.in/E_Payment_PO's_in_Karnataka.pdf"
    )