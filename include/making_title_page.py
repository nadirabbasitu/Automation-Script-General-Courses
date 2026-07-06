import include.global_vars
import os
import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Table, TableStyle, Paragraph
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

def generate_lab_title_pdfs(output_dir, gt_username, gt_name, gt_regnum, table_data, lab_eng):
    print(table_data)
    with open("config.json", 'r') as file:
        # Read JSON data
        data = json.load(file)
    
    semester = f'{include.global_vars.semester}{include.global_vars.year}'      # e.g., 'Spring2025'
    course_code = include.global_vars.course_code.lower()  # e.g., 'se102'
    # Access course_instructor
    course_instructor = data['semesters'][semester][course_code]['course_instructor']    
    batch = data['semesters'][f'{semester}'][f'{course_code}']['batch']
    session = data['semesters'][f'{semester}'][f'{course_code}']['session']

    course_name = data['semesters'][f'{semester}'][f'{course_code}']['course_name']
    department_name = data['semesters'][f'{semester}'][f'{course_code}']['department_name']

    output_path = os.path.join(output_dir, f"titlepage-{gt_username}_marked.pdf")
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter

    # Page 1 – Title
    #print(f"include/images/logo.png")
    logo_path = f"include/images/logo.png" # Ensure logo is in working directory
    logo_width = 216
    logo_height = 115
    c.drawImage(ImageReader(logo_path), width / 2 - logo_width / 2, height - 130, width=logo_width, height=logo_height)

    y = height - 160
    c.setFont("Times-Bold", 20)
    c.drawCentredString(width / 2, y, f"{department_name} - ITU")
    y -= 25
    c.setFont("Times-Bold", 18)
    assessment_name = include.global_vars.google_sheet_tab [:3]
    if assessment_name == 'Lab':
        c.drawCentredString(width / 2, y, f"{course_code.upper()}L: {course_name} Lab")
    else:
        c.drawCentredString(width / 2, y, f"{course_code.upper()}T: {course_name}")
    
    y -= 25
    c.setFont("Times-Bold", 20)
    c.drawCentredString(width / 2, y, f"{include.global_vars.semester} {include.global_vars.year} – {batch.upper()}")
    y -= 90
    c.setFont("Times-Bold", 20)
    c.drawCentredString(width / 2, y, "Lab Manual")
    y -= 30
    c.setFont("Times-Bold", 16)
    c.drawCentredString(width / 2, y, "Submitted by:")
    y -= 20
    c.setFont("Times-Roman", 16)
    c.drawCentredString(width / 2, y, gt_name)
    y -= 20
    c.drawCentredString(width / 2, y, gt_regnum.upper())
    y = 100
    c.setFont("Times-Bold", 16)
    c.drawString(80, y, f"Course Instructor: {course_instructor}")
    y -= 20
    c.drawString(80, y, f"Lab Engineer: {lab_eng}")
    c.showPage()

    # Page 2 – List of Experiments
    c.setFont("Times-Bold", 16)
    c.drawCentredString(width / 2, height - 60, "List of Experiments")

    styles = getSampleStyleSheet()
    styleN = styles["Normal"]
    styleN.fontName = "Times-Roman"
    styleN.fontSize = 12
    styleN.leading = 11

    table = Table(table_data, colWidths=[0.8 * inch, 5.0 * inch, 0.8 * inch])
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 12),
        ("ALIGN", (0, 0), (0, -1), "CENTER"),
        ("ALIGN", (1, 0), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))

    table.wrapOn(c, width, height)
    table_width = sum(table._colWidths)
    x_position = (width - table_width) / 2
    table.drawOn(c, x_position, height - 480)
    c.save()
    print(f"Generated PDF for: {gt_username}")


#**************Database Connection Eastablishing*******************
import json
import requests
def download_tab_as_csv(api_url, tab_name, output_file):
    # Define parameters for the request
    params = {"tab": tab_name}
    
    try:
        # Send GET request to the API
        response = requests.get(api_url, params=params)

        # Check response status
        if response.status_code == 200:
            with open(output_file, "wb") as file:
                file.write(response.content)  # Write the CSV content to the file
            print(f"CSV downloaded successfully: {output_file}")
        else:
            # Print error details
            print(f"Failed to download CSV. Status code: {response.status_code}")
            print("Response text:", response.text)

    except Exception as e:
        print(f"An error occurred: {e}")

def fetch_experiments_from_csv(csv_path, styleN):
    import pandas as pd
    from reportlab.platypus import Paragraph

    # Skip the first 2 rows (start from row 3)
    df = pd.read_csv(csv_path, skiprows=1)

    # Table header
    table_data = [["Lab No.", "Title of Experiment", "CLO No."]]
    x = input("How many list of experiments e.g 13 or 15 Enter any integer: ")
    counter = 0
    for _, row in df.iterrows():
        if counter >= int(x):
            break

        row_data = row.values  # numpy array
        if len(row_data) >= 9:  # must include index 0, 8, and 9
            lab_no = str(row_data[0]).strip()
            title = str(row_data[8]).strip()
            clo = str(row_data[9]).strip() if len(row_data) > 9 else "1,2,3,4"

            if lab_no and title:
                table_data.append([
                    lab_no + ".",
                    Paragraph(title, styleN),
                    clo
                ])
                counter += 1

    return table_data


def make_title_page(selected_semester, selected_course_code):
    # Define the path where the folder should be created
    base_path = f"semesters/{include.global_vars.semester}{include.global_vars.year}/{include.global_vars.course_code}/Lab_Manual/labs/"

    # Define the name of the new folder
    new_folder_name = "generated_lab0_manuals"

    # Combine the base path with the new folder name
    full_path = os.path.join(base_path, new_folder_name)

    # Create the folder
    os.makedirs(full_path, exist_ok=True)

    print(f"Folder '{new_folder_name}' created at path: {base_path}")
    print("")
    global sheet_instance, file
    print("I am Establishing Connection to Google Sheet")
    print("The purpose is to get Data from Google Sheet")
    try:
        with open('config.json', 'r') as file:
            config = json.load(file)
        # Access the 'semesters' dictionary
        semesters = config.get('semesters', {})
        
        API_URL = semesters[selected_semester][selected_course_code]["google_sheet_url_lab"]
        TAB_NAME = "Students"  # Replace with your tab name
        OUTPUT_FILE = f'{base_path}generated_lab0_manuals/title.csv'
        download_tab_as_csv(API_URL, TAB_NAME, OUTPUT_FILE)
    except Exception as e:
        print(f"Error: {e}")

    data = pd.read_csv(f'{base_path}generated_lab0_manuals/title.csv', skiprows=0)
    # rate through DataFrame columns
    #print(data.columns)
    result = data[data['4'].notnull()]
    print(result)
    result_length = len(result)
    title_pdf_path = f"{base_path}generated_lab0_manuals/title.pdf"
    output_dir = f"{base_path}generated_lab0_manuals"
    #print(output_dir)
    print("Length of result:", result_length-1)

    print("Again Establishing Connection to Google Sheet")
    print("Getting List of Experiments")
    try:
        with open('config.json', 'r') as file:
            config = json.load(file)
        # Access the 'semesters' dictionary
        semesters = config.get('semesters', {})
        
        API_URL = semesters[selected_semester][selected_course_code]["google_sheet_url_lab"]
        TAB_NAME = "Documentation Info"  # Replace with your tab name
        OUTPUT_FILE = f'{base_path}generated_lab0_manuals/experiments.csv'
        download_tab_as_csv(API_URL, TAB_NAME, OUTPUT_FILE)
    except Exception as e:
        print(f"Error: {e}")

    from reportlab.lib.styles import getSampleStyleSheet
    styles = getSampleStyleSheet()
    styleN = styles["Normal"]
    styleN.fontName = "Times-Roman"
    styleN.fontSize = 12
    styleN.leading = 11

    table_data = fetch_experiments_from_csv(OUTPUT_FILE, styleN)
    print(table_data)
    data = pd.read_csv(f'{base_path}generated_lab0_manuals/experiments.csv', skiprows=0)
    print(data)
    lab_eng = data.at[17, '1']
    print("Lab: "+ lab_eng)
    count = 0
    for i in range(1, result_length):
        print(i)
        gt_username = result.values[i][4]
        gt_regnum = result.values[i][1]
        gt_name = result.values[i][2]
        print(gt_username)
        print(gt_regnum)
        print(gt_name)
        count = count +1
        generate_lab_title_pdfs(output_dir, gt_username, gt_name, gt_regnum, table_data, lab_eng)
    print("")
    print("")
    print(f"Total Title Pages Generated are: {count}")
    print("")
    print("")
