import os

from pdf_reader import extract_text_from_pdf
from ai_extractor import extract_with_ai

pdf = os.path.join(
    "downloads",
    "AEE RPC.pdf"
)

text = extract_text_from_pdf(pdf)

result = extract_with_ai(text)

print("\n==============================")
print("FINAL RESULT")
print("==============================\n")

print(result)