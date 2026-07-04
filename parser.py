import re


class KPSCParser:

    def __init__(self, text):
        self.text = text

    def clean(self):
        return " ".join(self.text.split())

    # ===========================================
    # POST NAME
    # ===========================================

    def extract_post_name(self):

        text = self.clean()

        patterns = [
            r'RECRUITMENT OF\s+(.+?)(?:\.|$)',
            r'NOTIFICATION FOR\s+(.+?)(?:\.|$)',
            r'Appointment of\s+(.+?)(?:\.|$)'
        ]

        for pattern in patterns:

            match = re.search(pattern, text, re.IGNORECASE)

            if match:
                return match.group(1).strip()

        if "Assistant Executive Engineer" in text:
            return "Assistant Executive Engineer"

        if "Assistant Engineer" in text:
            return "Assistant Engineer"

        return "Not Found"

    # ===========================================
    # VACANCIES
    # ===========================================

    def extract_vacancies(self):

        text = self.clean()

        patterns = [
            r'Total\s*Posts\s*[:\-]?\s*(\d+)',
            r'Number\s*of\s*Posts\s*[:\-]?\s*(\d+)',
            r'(\d+)\s*Posts',
            r'(\d+)\s*Vacancies'
        ]

        for pattern in patterns:

            match = re.search(pattern, text, re.IGNORECASE)

            if match:
                return match.group(1)

        return "Not Found"

    # ===========================================
    # SALARY
    # ===========================================

    def extract_salary(self):

        text = self.clean()

        patterns = [
            r'₹\s*[\d,]+\s*[-–]\s*₹?\s*[\d,]+',
            r'\d{2},\d{3}\s*[-–]\s*\d{2},\d{3}',
            r'\d+\s*-\s*\d+'
        ]

        for pattern in patterns:

            match = re.search(pattern, text)

            if match:
                return match.group()

        return "Not Found"

    # ===========================================
    # DATES
    # ===========================================

    def extract_dates(self):

        dates = re.findall(
            r'\d{2}[-/.]\d{2}[-/.]\d{4}',
            self.text
        )

        if len(dates) >= 2:
            return dates[0], dates[1]

        return "Not Found", "Not Found"

    # ===========================================
    # QUALIFICATION
    # ===========================================

    def extract_qualification(self):

        match = re.search(
            r'Must be a holder.*?Engineering\.',
            self.text,
            re.DOTALL | re.IGNORECASE
        )

        if match:

            return " ".join(
                match.group().split()
            )

        return "Not Found"

    # ===========================================
    # MAIN PARSER
    # ===========================================

    def parse(self):

        start_date, last_date = self.extract_dates()

        return {

            "Post": self.extract_post_name(),

            "Vacancies": self.extract_vacancies(),

            "Salary": self.extract_salary(),

            "Start Date": start_date,

            "Last Date": last_date,

            "Qualification": self.extract_qualification()

        }