import fitz
import os

DOWNLOAD_FOLDER = "downloads"


def extract_text_from_pdf(pdf_path):
    try:
        document = fitz.open(pdf_path)

        text = ""

        for page in document:
            text += page.get_text()

        document.close()

        return text

    except Exception as e:
        print("❌ PDF Read Error")
        print(e)
        return None


if __name__ == "__main__":

    files = [
        f for f in os.listdir(DOWNLOAD_FOLDER)
        if f.lower().endswith(".pdf")
    ]

    if not files:
        print("No PDFs found.")
        exit()

    latest_pdf = os.path.join(DOWNLOAD_FOLDER, files[-1])

    print("Reading:", latest_pdf)

    text = extract_text_from_pdf(latest_pdf)

    if text:

        # Save full text to UTF-8 file
        with open("output.txt", "w", encoding="utf-8") as f:
            f.write(text)

        print("✅ Text saved to output.txt")