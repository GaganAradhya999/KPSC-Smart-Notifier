from pdf_reader import extract_text_from_pdf
from parser import KPSCParser
import os

pdf = os.path.join("downloads", "AEE RPC.pdf")

text = extract_text_from_pdf(pdf)

parser = KPSCParser(text)

details = parser.parse()

print("\n========== KPSC AI PARSER ==========\n")

for key, value in details.items():
    print(f"{key}:")
    print(value)
    print("-" * 60)