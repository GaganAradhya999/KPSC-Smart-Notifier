import fitz
import re


def extract_details(pdf_path):

    doc = fitz.open(pdf_path)

    text = ""

    for page in doc:
        text += page.get_text()

    details = {}

    # -----------------------
    # Vacancies
    # -----------------------
    vacancies = re.search(r'(\d+)\s*$', text, re.MULTILINE)

    if vacancies:
        details["Vacancies"] = vacancies.group(1)

    # -----------------------
    # Salary
    # -----------------------
    salary = re.search(r'(\d+\s*-\s*\d+)', text)

    if salary:
        details["Salary"] = salary.group(1)

    # -----------------------
    # Dates
    # -----------------------
    dates = re.findall(r'\d{2}-\d{2}-\d{4}', text)

    if len(dates) >= 2:
        details["Start Date"] = dates[0]
        details["Last Date"] = dates[1]

    # -----------------------
    # Qualification
    # -----------------------
    q = re.search(
        r"Must be a holder of Degree.*?Engineering\.",
        text,
        re.DOTALL
    )

    if q:
        details["Qualification"] = q.group(0).replace("\n", " ")

    return details


if __name__ == "__main__":

    info = extract_details("downloads/AEE RPC.pdf")

    print("\n========== AI EXTRACTION ==========\n")

    for k, v in info.items():
        print(f"{k} : {v}")