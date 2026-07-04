import json
import ollama


def extract_with_ai(text):

    prompt = f"""
You are an expert at reading Karnataka Public Service Commission (KPSC) recruitment notifications.

Extract ONLY the following information.

Return ONLY valid JSON.

{{
    "post_name": "",
    "department": "",
    "vacancies": "",
    "qualification": "",
    "age_limit": "",
    "salary": "",
    "application_start": "",
    "last_date": "",
    "application_fee": "",
    "selection_process": ""
}}

Notification:

{text[:12000]}
"""

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response["message"]["content"]

    print("\n========== AI RESPONSE ==========\n")
    print(answer)

    try:
        return json.loads(answer)

    except Exception:

        print("\n⚠ AI did not return valid JSON.")
        return answer