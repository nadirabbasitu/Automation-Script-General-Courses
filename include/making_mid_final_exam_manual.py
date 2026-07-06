import os #python built in
from docx import Document
import include.global_vars
import glob
import subprocess #python built in 
import shutil #python built in
import PyPDF2
from PyPDF2 import PdfReader, PdfWriter, PdfMerger
import pandas as pd

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Preformatted
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT

import glob
import re
import os
import string
import subprocess


def sanitize_content(content):
    return content

def sanitize_contentt(content):
    # Escape special characters
    content = content.replace("&", "&amp;")
    content = content.replace("<", "&lt;")
    content = content.replace(">", "&gt;")
    content = content.replace('"', "&quot;")
    content = content.replace("'", "&apos;")
    return content


def append_lab_pdf_in_front(lab_pdf_path, prefix, directory_path):
    # Get a list of PDF files with the specified prefix in the specified directory
    pdf_files = [file for file in os.listdir(directory_path) if file.startswith(prefix) and file.endswith('.pdf')]

    # Open the lab PDF file
    with open(lab_pdf_path, 'rb') as lab_pdf_file:
        lab_pdf_reader = PyPDF2.PdfReader(lab_pdf_file)

        # Iterate through each PDF file
        for pdf_file in pdf_files:
            pdf_path = os.path.join(directory_path, pdf_file)
            # Open the current PDF file
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)

                # Create a PdfWriter object for concatenation
                pdf_writer = PyPDF2.PdfWriter()

                # Add pages from lab PDF to the beginning
                for page in lab_pdf_reader.pages:
                    pdf_writer.add_page(page)

                # Add pages from the current PDF file
                for page in pdf_reader.pages:
                    pdf_writer.add_page(page)

                # Write the concatenated PDF to a new file with original name
                with open(pdf_path, 'wb') as output_file:
                    pdf_writer.write(output_file)

from PyPDF2 import PdfReader, PdfWriter
import os

def remove_first_page_from_pdfs(prefix, directory_path):
    """
    Removes the first page from all PDF files in the given directory
    that start with the given prefix. Overwrites each file with the updated version.
    """
    print("Removing first pages from PDFs...")
    pdf_files = [
        file for file in os.listdir(directory_path)
        if file.startswith(prefix) and file.endswith('.pdf')
    ]

    for file in pdf_files:
        file_path = os.path.join(directory_path, file)
        reader = PdfReader(file_path)
        writer = PdfWriter()

        if len(reader.pages) <= 1:
            print(f"Skipping {file} (only one page)")
            continue

        for page in reader.pages[1:]:  # Skip the first page
            writer.add_page(page)

        with open(file_path, 'wb') as out:
            writer.write(out)

    print("✅ First pages removed from all PDFs.")


def add_blank_page_to_pdfs(prefix, directory_path):
    """
    Adds a blank page at the beginning of each PDF in the given directory
    that starts with the specified prefix. Overwrites each file.
    """
    print("Adding blank pages to PDFs...")
    pdf_files = [
        file for file in os.listdir(directory_path)
        if file.startswith(prefix) and file.endswith('.pdf')
    ]

    for file in pdf_files:
        file_path = os.path.join(directory_path, file)
        reader = PdfReader(file_path)
        writer = PdfWriter()

        # Use the size of the first page to match dimensions
        first_page = reader.pages[0]
        width = first_page.mediabox.width
        height = first_page.mediabox.height

        # Add a blank page first
        writer.add_blank_page(width=width, height=height)

        # Then add the rest of the pages
        for page in reader.pages:
            writer.add_page(page)

        with open(file_path, 'wb') as out:
            writer.write(out)

    print("✅ Blank pages added to all PDFs.")


def make_exam_manuals():
    os.system('clear')
    print("Making Manuals ...")
    try:
        labno=include.global_vars.google_sheet_tab.lower()
        mak_dir_manual = f"{include.global_vars.evaluation_path}/generated_{labno}_manuals"
        os.makedirs(mak_dir_manual, exist_ok=True)
        print(f"Folder generated_{labno}_manuals created successfully")
    except Exception as e:
        print(f"Folder generated_{labno}_manuals NOT created successfully")    
    
    # Construct the source PDF file path
    source_pdf_path = os.path.join(include.global_vars.evaluation_path, include.global_vars.github_repo_prefix, f'{labno}.pdf')

    # Check if the PDF file exists
    if os.path.exists(source_pdf_path):
        # Perform the copy operation
        shutil.copy(source_pdf_path, mak_dir_manual)
    current_directory = os.getcwd()
    dir_path = include.global_vars.evaluation_path
    #print(dir_path)
    paths = os.listdir(dir_path)
    prefix =f"{include.global_vars.github_repo_prefix}-"
    for path in paths:
        full_path = os.path.join(dir_path, path)
        if os.path.isdir(full_path) and path.startswith(prefix):
            print("Processing Directory:", full_path)
            
            cpp_files = glob.glob(os.path.join(full_path, '*.cpp'))
            h_files = glob.glob(os.path.join(full_path, '*.h'))
            # Exclude test.cpp
            if os.path.exists(os.path.join(full_path, 'test.cpp')):
                cpp_files.remove(os.path.join(full_path, 'test.cpp'))

            # Read content from .cpp files
            file_contents = {}
            for cpp_file in cpp_files:
                with open(cpp_file, "r") as file:
                    content = file.read()
                    sanitized_content = sanitize_content(content)
                    file_contents[cpp_file] = sanitized_content

            # Read content from .h files
            for h_file in h_files:
                with open(h_file, "r") as file:
                    content = file.read()
                    sanitized_content = sanitize_content(content)
                    file_contents[h_file] = sanitized_content
            # Generate PDF using ReportLab
            pdf_path = f"{full_path}/{path}.pdf"
            print(pdf_path)
            doc = SimpleDocTemplate(pdf_path, pagesize=letter)
            styles = getSampleStyleSheet()

            # Create a style for code blocks (Preformatted) with Times New Roman font
            code_style = ParagraphStyle(name='Code', fontName='Times-Roman', fontSize=11, leading=11)

            # Create a list to hold the content
            formatted_content = []
            sorted_files = sorted(file_contents.items(), key=lambda x: x[0], reverse=True)
            # Add the file contents as code blocks
            for filename, file_content in sorted_files:
                filename = os.path.basename(filename).capitalize()  # Extract only the filename
                formatted_content.append(Paragraph(filename, styles['Heading2']))
                code_block = Preformatted(file_content, code_style)
                formatted_content.append(code_block)
                formatted_content.append(Paragraph("---------------------------------------------------------------", styles['Normal']))

            # List of files to read
            gtc_file = os.path.join(full_path, f"{include.global_vars.github_repo_prefix}_given_test_cases.txt")
            rtc_file = os.path.join(full_path, f"{include.global_vars.github_repo_prefix}_replaced_test_cases.txt")
            print(gtc_file)
            files_to_read = [gtc_file, rtc_file]

            # Iterate through the files and add their content as code blocks
            name_to_read = ["Given Test Cases: (Provisional Check) ","Replaced Test Cases (Provisional Check)"]
            styles = getSampleStyleSheet()
            code_style = styles["Code"]
            for i, filename in enumerate(files_to_read):
                if os.path.exists(filename):
                    with open(filename, "r") as file:
                        file_content = file.read()
                        formatted_content.append(Paragraph(name_to_read[i], styles['Heading2']))
                        code_block = Preformatted(file_content, code_style)
                        formatted_content.append(code_block)
                        formatted_content.append(Paragraph("---------------------------------------------------------------", styles['Normal']))
                else:
                    formatted_content.append(Paragraph(name_to_read[i], styles['Heading2']))
                    formatted_content.append(Paragraph("None", styles['Normal']))
            # Build the PDF document
            doc.build(formatted_content)

            print("PDF document saved:", pdf_path)
            destination_dir = f"{include.global_vars.evaluation_path}/generated_{labno}_manuals"
            # Move the PDF file to the destination directory
            shutil.move(pdf_path, os.path.join(destination_dir, os.path.basename(pdf_path)))
            print("PDF file moved to:", destination_dir)

    input_path = f"{include.global_vars.evaluation_path}/generated_{labno}_manuals/{labno}.pdf"
    print(input_path)
    try:
        print("")
        print("")
        x = input(f"Have you added {include.global_vars.google_sheet_tab.lower()}.pdf in {mak_dir_manual} folder, Please press any key after adding: ")
        print("")
        print("")
        append_lab_pdf_in_front(input_path, f"{include.global_vars.github_repo_prefix}",mak_dir_manual)
        print("Removing front pages in all pdf")
        remove_first_page_from_pdfs(f"{include.global_vars.github_repo_prefix}", mak_dir_manual)
        print("Adding blank pages in all pdf")
        add_blank_page_to_pdfs(f"{include.global_vars.github_repo_prefix}", mak_dir_manual)
        print("Complete lab manuals created successfully")
    except Exception as e:
        print("Try Again Path is not set")
    #print(f"{mak_dir_manual} is moving")
    #shutil.move(mak_dir_manual,"student_manual/")
    #merge_pdfs_with_prefix(prefix, f'{labno}_modified.pdf', mak_dir_manual)
    #print(f"Done! Directory {mak_dir_manual} moved successfully!!")


from PyPDF2 import PdfWriter, PdfReader
import io
from reportlab.pdfgen import canvas

from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, Image
)
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet, ParagraphStyle
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.lib import colors
import textwrap

def draw_on_front_page(coordinates, gt_username, gt_user_path, plag, chec_comm, total_marks, total_time, exam_type):
    with open("config.json", 'r') as file:
        # Read JSON data
        data = json.load(file)
    semester = f'{include.global_vars.semester}{include.global_vars.year}'
    course_code = include.global_vars.course_code.lower()  # e.g., 'se102'
    course_name = data['semesters'][f'{semester}'][f'{course_code}']['course_name']
    course_instructor = data['semesters'][semester][course_code]['course_instructor']

    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)

    # Accessing values from the coordinates list
    x1, y1, post_date = coordinates[0]
    x2, y2, reg_num = coordinates[1]
    x3, y3, name = coordinates[2]
    x4, y4, chec_date = coordinates[3]
    x5, y5, lab_eng = coordinates[4]
    x6, y6, total = coordinates[5]

    # --- Logo ---
    try:
        can.drawImage("include/images/logo.png", x=235, y=750, width=120, height=60)
    except:
        can.setFont("Times-Bold", 12)
        can.drawCentredString(300, 770, "Information Technology University")

    # --- Titles ---
    can.setFont("Times-Bold", 14)
    can.drawCentredString(300, 720, f"{course_code.upper()}L: {course_name} Lab")
    can.setFont("Times-Bold", 12)
    can.drawCentredString(300, 700, f"{exam_type} Exam ({include.global_vars.semester} {include.global_vars.year})")

    # --- Name & Roll# line ---
    # --- Name (left aligned) ---
    can.setFont("Times-Bold", 11)
    can.drawString(60, 675, "Name:")
    can.setFont("Times-Roman", 11)
    can.drawString(95, 675, name)

    # --- Roll# (right aligned) ---
    roll_label = "Roll#:"
    roll_label_width = can.stringWidth(roll_label, "Times-Bold", 11)
    reg_num_width   = can.stringWidth(reg_num, "Times-Roman", 11)

    right_margin = 540
    x_roll_label = right_margin - (roll_label_width + reg_num_width + 5)

    can.setFont("Times-Bold", 11)
    can.drawString(x_roll_label, 675, roll_label)

    can.setFont("Times-Roman", 11)
    can.drawString(x_roll_label + roll_label_width + 5, 675, reg_num)

    # --- Instructions ---
    can.setFont("Times-Bold", 11)
    can.drawString(60, 650, "Instructions:")
    can.setFont("Times-Roman", 10)
    instructions = [
        "1. Rename the folder of code to your roll no.",
        "2. You have to attempt this question on computer, submit soft copy of code.",
        "3. Time allowed is the maximum time allowed to solve the paper.",
        "4. It is a closed book and closed notes exam.",
        "5. Every question has the marks mentioned, so manage the time and answers accordingly.",
        "6. Do not take any assumption without mentioning it.",
        "7. Cheating or helping others will result in cancellation of your exam.",
        "8. Connecting to internet or using browsers will result in cancellation.",
        "9. Ensure you have a working IDE and environment as shared in class.",
        "10. Code with compilation errors will be marked zero."
    ]
    y = 635
    for line in instructions:
        can.drawString(70, y, line)
        y -= 13

    # --- CLOs ---
    can.setFont("Times-Bold", 11)
    can.drawString(60, y - 5, "CLO’s:")
    can.setFont("Times-Roman", 10)
    clos = [
        "1. Apply C++ techniques, such as composition of objects, operator overloading, dynamic memory allocation, inheritance, polymorphism, file I/O and exception handling. Utilize and reproduce C++ classes using appropriate encapsulation.",
        "2. Build solutions using modern tools (Clion, Cygwin & other IDE's) and utilize versioning capabilities of tools like GitHub",
        "3. Value collaborative and individual work for solving problems.",
        "4. Able to complete solutions to programming problems independently, by following guidelines and/or specifications"
    ]
    y -= 25
    for clo in clos:
        wrapped_lines = textwrap.wrap(clo, width=100)  # wrap at 130 characters
        for line in wrapped_lines:
            can.drawString(70, y, line)
            y -= 13
        y -= 3  # extra space between CLOs

    # --- Time allowed & Maximum Marks ---
    can.setFont("Times-Bold", 11)
    can.drawString(60, y - 5, f"Time allowed: {total_time} Minutes")
    can.drawRightString(540, y - 5, f"Maximum Marks: {total_marks}")
    y -= 25

    # --- Marks Table ---
    from reportlab.lib import colors

    can.setFont("Times-Roman", 10)

    # Table dimensions
    table_x = 60
    table_y = y
    col_widths = [140, 200, 130]
    row_heights = [20, 20, 20, 20]

    # --- Draw grey header background ---
    can.setFillColor(colors.lightgrey)
    can.rect(table_x, table_y - row_heights[0], sum(col_widths), row_heights[0], fill=1)

    # --- Reset to black for lines and text ---
    can.setFillColor(colors.black)

    # Draw outer rectangle
    can.rect(table_x, table_y - sum(row_heights), sum(col_widths), sum(row_heights))

    # Draw horizontal lines
    current_y = table_y
    for h in row_heights:
        current_y -= h
        can.line(table_x, current_y, table_x + sum(col_widths), current_y)

    # Draw vertical lines
    current_x = table_x
    for w in col_widths[:-1]:  # leave last edge
        current_x += w
        can.line(current_x, table_y, current_x, table_y - sum(row_heights))

    # Fill in cells
    cell_x = table_x
    cell_y = table_y

    # Row 1: Header
    can.setFont("Times-Bold", 10)
    can.drawString(cell_x + 10, cell_y - 15, "Question")

    q1 = "1"
    q1_x = cell_x + col_widths[0] + (col_widths[1] - can.stringWidth(q1, "Times-Bold", 10)) / 2
    can.drawString(q1_x, cell_y - 15, q1)

    can.drawString(cell_x + col_widths[0] + col_widths[1] + 30, cell_y - 15, "Total")

    # Row 2: CLO
    can.setFont("Times-Roman", 10)
    can.drawString(cell_x + 10, cell_y - 35, "CLO")

    clo_val = "1"
    clo_x = cell_x + col_widths[0] + (col_widths[1] - can.stringWidth(clo_val, "Times-Roman", 10)) / 2
    can.drawString(clo_x, cell_y - 35, clo_val)

    # Row 3: Total Marks
    can.drawString(cell_x + 10, cell_y - 55, "Total Marks")

    tm_val = str(total_marks)
    tm_x = cell_x + col_widths[0] + (col_widths[1] - can.stringWidth(tm_val, "Times-Roman", 10)) / 2
    can.drawString(tm_x, cell_y - 55, tm_val)

    can.drawString(cell_x + col_widths[0] + col_widths[1] + 30, cell_y - 55, tm_val)

    # Row 4: Marks Obtained
    can.drawString(cell_x + 10, cell_y - 75, "Marks Obtained")

    # Conditional coloring
    try:
        total_float = float(total)
        threshold = float(total_marks) * 0.5
        if total_float >= threshold:
            can.setFillColor(colors.green)
        else:
            can.setFillColor(colors.red)
    except:
        can.setFillColor(colors.black)

    mo_val = str(total)
    mo_x = cell_x + col_widths[0] + (col_widths[1] - can.stringWidth(mo_val, "Times-Roman", 10)) / 2
    can.drawString(mo_x, cell_y - 75, mo_val)
    can.drawString(cell_x + col_widths[0] + col_widths[1] + 30, cell_y - 75, mo_val)

    can.setFillColor(colors.black)  # Reset to black

    # Adjust y position after table
    y = cell_y - sum(row_heights) - 20

    # --- Teaching Team ---
    can.setFont("Times-Bold", 11)
    label = "Teaching Team:"
    label_width = can.stringWidth(label, "Times-Bold", 11)

    can.setFont("Times-Roman", 11)
    names = " Nadir Abbas, Bilal Arshad, Nahl Adeel & Zainab Bashir"
    names_width = can.stringWidth(names, "Times-Roman", 11)

    # Calculate total width and start x position to center
    total_width = label_width + names_width
    x_start = 300 - (total_width / 2)

    # Draw the label and names
    can.setFont("Times-Bold", 11)
    can.drawString(x_start, y, label)

    can.setFont("Times-Roman", 11)
    can.drawString(x_start + label_width, y, names)

    y -= 30

    # --- Instructor Name (left side) ---
    can.setFont("Times-Bold", 11)
    can.drawString(60, y, "Instructor Name:")
    can.setFont("Times-Roman", 11)
    can.drawString(145, y, f"{course_instructor}")  # plain text name

    # --- Signature (right side) ---
    label = "Signature:"
    value = f"{course_instructor}"  # Urdu or stylized value (or your own string)

    label_width = can.stringWidth(label, "Times-Bold", 11)
    value_width = can.stringWidth(value, "Helvetica-Oblique", 11)  # Or use a cursive font if installed

    x_end = 540
    x_label = x_end - (label_width + value_width + 5)

    # Draw label
    can.setFont("Times-Bold", 11)
    can.drawString(x_label, y, label)

    # Draw value in stylized font
    can.setFont("Helvetica-Oblique", 11)  # change to "BrushScriptMT" or another signature font if installed
    can.setFillColor(colors.red)
    can.drawString(x_label + label_width + 5, y, value)
    can.setFillColor(colors.black)
    y -= 40
    # --- Comments Section ---
    can.setFont("Times-Bold", 11)
    can.drawString(60, y, "Comments:")
    y -= 15  # move down for comment text

    # Wrap the comment text to fit page width (~90 characters)
    can.setFont("Times-Roman", 10)
    can.setFillColor(colors.green)
    wrapped_lines = textwrap.wrap(str(chec_comm), width=90)

    for line in wrapped_lines:
        can.drawString(70, y, line)
        y -= 13  # space between lines

    can.save()
    packet.seek(0)

    # Merge the drawing with the existing first page
    overlay = PdfReader(packet)
    base_pdf = PdfReader(open(f"{gt_user_path}-{gt_username}.pdf", "rb"))
    writer = PdfWriter()

    page = base_pdf.pages[0]
    page.merge_page(overlay.pages[0])
    writer.add_page(page)

    for pg in base_pdf.pages[1:]:
        writer.add_page(pg)

    with open(f"{gt_user_path}-{gt_username}_marked.pdf", "wb") as f:
        writer.write(f)

    print(f"✅ Midterm layout drawn successfully on {gt_user_path}-{gt_username}_marked.pdf")
    
    # # Read your existing PDF
    # existing_pdf = PdfReader(open(f"{gt_user_path}-{gt_username}.pdf", "rb"))
    
    # output = PdfWriter()
    # page = existing_pdf.pages[0]
    # page.merge_page(new_pdf.pages[0])
    # output.add_page(page)
    # # Add each page of the existing PDF to the new PDF
    # for page_num in range(1,len(existing_pdf.pages)):  # Skip the last page of the existing PDF
    #     output.add_page(existing_pdf.pages[page_num])
    # # Finally, write "output" to a real file
    # with open(f"{gt_user_path}-{gt_username}_marked.pdf", "wb") as output_stream:
    #     output.write(output_stream)


def student_manuals_previous(gt_username, gen_manuals_dir, comments_col, total_marks, total_time, exam_type):
    
    data = pd.read_csv(f'{include.global_vars.evaluation_path}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals/{include.global_vars.google_sheet_tab.lower()}.csv', skiprows=0)
    # rate through DataFrame columns
    #print(data.columns)
    try:
        result = data[data['4'] == gt_username]
        #print(result)
        #print("Rubrics Marks")
        #Front
        post_date = data.at[3, '1']
        name = result['2'].values[0]
        user = name
        reg_num = result["1"].values[0].lower()
        chec_date = data.at[4, '1']
        lab_eng = data.at[5, '1']
        total = result["6"].values[0]
        plag = result['11'].values[0]
        chec_comm = result[f'{comments_col}'].values[0]

        print("Plagiarism: ", plag)
        print("Comments/Plagiarism Match: ", chec_comm)
        print("Total: ", total)

        #print("Post Date: ", name)
        coordinates_front = [
            (365, 630, post_date),
            (412, 647, reg_num),
            (92, 647, name),
            (332, 110, total), # not colored
            (410, 85, lab_eng),
            (460, 110, total)
        ]
        #Rubric
        
        #print(os.getcwd())
        prefix = include.global_vars.github_repo_prefix
        gt_user_path = os.path.join(gen_manuals_dir , prefix)
        #print(gt_user_path)
        draw_on_front_page(coordinates_front, gt_username, gt_user_path, plag, chec_comm, total_marks, total_time, exam_type)
        #draw_on_rubrics_page(coordinates_rubrics, plag, chec_comm, gt_username, gt_user_path)
    except Exception as e:
        print(f"User does not exist!!")
        print(e)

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

def mark_generated_exam_manuals():
    #global sheet_instance, file
    gen_manuals_dir = f"{include.global_vars.evaluation_path}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals"
    paths = os.listdir(gen_manuals_dir)
    print("I am Establishing Connection to Google Sheet")
    print("The purpose is to get Data from Google Sheet")
    try:
        API_URL = include.global_vars.google_sheet_script_url
        TAB_NAME = include.global_vars.evaluation_name  # Replace with your tab name
        OUTPUT_FILE = f"{gen_manuals_dir}/{include.global_vars.evaluation_name.lower()}.csv"
        download_tab_as_csv(API_URL, TAB_NAME, OUTPUT_FILE)
    except Exception as e:
        print(f"Error: {e}")
    data = pd.read_csv(f'{include.global_vars.evaluation_path}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals/{include.global_vars.google_sheet_tab.lower()}.csv', skiprows=0)
    # rate through DataFrame columns
    print(data.columns)
    x = input("Have you added exam csv file e.g lab16.csv if yes then press any key: ")
    comments_col = input("Enter comments column index from google sheet: ")
    total_marks = input("Enter total marks: ")
    total_time = input("Enter total time allowed for exam in minutes e.g 120: ")
    print("Select Exam Type:")
    print("1 - Midterm")
    print("2 - Final")
    choice = input("Enter 1 or 2: ").strip()
    if choice == '1':
        exam_type = "Midterm"
    elif choice == '2':
        exam_type = "Final"

    for path in paths:
        if path.startswith(include.global_vars.github_repo_prefix):
            #print(path)
            # Remove the prefix using str.removeprefix()
            variable_name_without_prefix = path.removeprefix(f"{include.global_vars.github_repo_prefix}-")
            #print(variable_name_without_prefix[:-4])  # Output: "variable"
            gt_username = variable_name_without_prefix[:-4]
            #print(gt_username)
            #print(gen_manuals_dir)
            #student_manuals(gt_username, gen_manuals_dir)
            student_manuals_previous(gt_username, gen_manuals_dir, comments_col, total_marks, total_time, exam_type)
    
    user_input = input("Do you want to move the generated manuals? (yes/y to continue): ").strip().lower()
    if user_input in ['yes', 'y']:
        # Source directory
        source_dir = gen_manuals_dir
        # Destination directory
        destination_dir = f'{include.global_vars.course_code}/Lab_Manual/labs'
        manual_dest_dir = f'{destination_dir}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals'
        # Check if the destination directory already exists
        if os.path.exists(manual_dest_dir):
            # Remove the existing destination directory
            shutil.rmtree(manual_dest_dir)

        # Copy the source directory to the destination
        shutil.move(source_dir, destination_dir)

        print(f"Moved '{source_dir}' to '{destination_dir}' and overwrote existing directory")
    else:
        print("Operation cancelled.")
