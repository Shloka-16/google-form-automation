import os
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from PyPDF2 import PdfReader, PdfWriter

def run():
    SHEET_NAME = "Application Form USCIS G-1145 (Responses)"
    PDF_TEMPLATE = "G-1145-unlocked.pdf"
    DASHBOARD_DIR = "filled_forms"

    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]
    creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
    client = gspread.authorize(creds)

    sheet = client.open(SHEET_NAME).sheet1
    records = sheet.get_all_records()

    os.makedirs(DASHBOARD_DIR, exist_ok=True)

    for record in records:
        pdf_data = {
            "LastName[0]": record.get("Applicant/Petitioner Full Last Name", ""),
            "FirstName[0]": record.get("Applicant/Petitioner Full First Name", ""),
            "MiddleName[0]": record.get("Applicant/Petitioner Full Middle Name", ""),
            "Email[0]": record.get("Email Address", ""),
            "MobilePhoneNumber[0]": record.get("Mobile Phone Number (Text Message)", "")
        }

        reader = PdfReader(PDF_TEMPLATE)
        writer = PdfWriter()
        for page in reader.pages:
            writer.add_page(page)

        writer.update_page_form_field_values(writer.pages[0], pdf_data)

        output_path = os.path.join(DASHBOARD_DIR, f"{record['Applicant/Petitioner Full First Name']}_{record['Applicant/Petitioner Full Last Name']}.pdf")
        with open(output_path, "wb") as f_out:
            writer.write(f_out)

    print("Automation run completed!")
