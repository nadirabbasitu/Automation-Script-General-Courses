import os #python built in
from docx import Document
import include.global_vars
import glob
import subprocess #python built in 
import shutil #python built in
import PyPDF2
from PyPDF2 import PdfReader, PdfWriter, PdfMerger
import pandas as pd

def read_file_content(file_path):
    with open(file_path, 'r', encoding="ISO-8859-1") as file:
        content = file.read()
    return content

############################ Making Blank Manuals Ended #########################


def remove_last_page_and_save(input_path, last_page_name):
    with open(input_path, 'rb') as input_file:
        reader = PyPDF2.PdfReader(input_file)

        # Copy all pages except the last page
        writer = PyPDF2.PdfWriter()
        for page_num in range(len(reader.pages) - 1):
            writer.add_page(reader.pages[page_num])

        # Write the modified PDF (without the last page) to the original input file
        with open(input_path, 'wb') as output_file:
            writer.write(output_file)

def remove_first_page_from_all_pdfs(prefix, directory_path):
    pdf_files = [file for file in os.listdir(directory_path) if file.startswith(prefix) and file.endswith('.pdf')]

    for pdf_file in pdf_files:
        input_path = os.path.join(directory_path, pdf_file)
        temp_output_path = input_path + ".temp"

        with open(input_path, 'rb') as input_file:
            reader = PyPDF2.PdfReader(input_file)
            writer = PyPDF2.PdfWriter()

            for page_num in range(1, len(reader.pages)):
                writer.add_page(reader.pages[page_num])

            with open(temp_output_path, 'wb') as output_file:
                writer.write(output_file)

        # Replace the original file
        shutil.move(temp_output_path, input_path)

def create_blank_letter_pdf():
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    c.showPage()
    c.save()
    buffer.seek(0)
    return PyPDF2.PdfReader(buffer)

def prepend_front_page_to_all_pdfs(prefix, directory_path):
    pdf_files = [file for file in os.listdir(directory_path) if file.startswith(prefix) and file.endswith('.pdf')]

    for pdf_file in pdf_files:
        target_pdf_path = os.path.join(directory_path, pdf_file)
        temp_output_path = target_pdf_path + ".temp"

        writer = PyPDF2.PdfWriter()

        # Create and add a blank letter-sized page
        blank_pdf_reader = create_blank_letter_pdf()
        writer.add_page(blank_pdf_reader.pages[0])

        # Read and append the original PDF pages
        with open(target_pdf_path, 'rb') as target_file:
            target_reader = PyPDF2.PdfReader(target_file)
            for page in target_reader.pages:
                writer.add_page(page)

        with open(temp_output_path, 'wb') as output_file:
            writer.write(output_file)

        shutil.move(temp_output_path, target_pdf_path)


def extract_last_page(input_path, output_path):
    # Open lab4.pdf
    with open(input_path, 'rb') as input_file:
        reader = PyPDF2.PdfReader(input_file)

        # Get the last page
        last_page = reader.pages[-1]

        # Write the last page to rubrics.pdf
        with open(output_path, 'wb') as output_file:
            writer = PyPDF2.PdfWriter()
            writer.add_page(last_page)
            writer.write(output_file)
def append_lab_pdf_in_front(lab_pdf_path, prefix, directory_path):
    # Get a list of PDF files with the specified prefix in the specified directory
    pdf_files = [file for file in os.listdir(directory_path) if file.startswith(prefix) and file.endswith('.pdf')]
    #(pdf_files)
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
def append_rubrics_to_prefix(prefix, directory_path, rubrics_pdf_path):
    # Get a list of PDF files with the specified prefix in the specified directory
    pdf_files = [file for file in os.listdir(directory_path) if file.startswith(prefix) and file.endswith('.pdf')]
    
    # Open the rubrics PDF file
    with open(rubrics_pdf_path, 'rb') as rubrics_pdf_file:
        rubrics_pdf_reader = PyPDF2.PdfReader(rubrics_pdf_file)
        rubrics_page = rubrics_pdf_reader.pages[0]

        # Iterate through each PDF file
        for pdf_file in pdf_files:
            pdf_path = os.path.join(directory_path, pdf_file)

            # Open the current PDF file
            with open(pdf_path, 'rb') as pdf_input_file:
                pdf_input_reader = PyPDF2.PdfReader(pdf_input_file)

                # Create a PdfWriter object for concatenation
                pdf_writer = PyPDF2.PdfWriter()

                # Add pages from the current PDF file
                for page in pdf_input_reader.pages:
                    pdf_writer.add_page(page)

                # Add rubrics page to the end
                pdf_writer.add_page(rubrics_page)

                # Write the concatenated PDF to a new file with original name
                with open(pdf_path, 'wb') as pdf_output_file:
                    pdf_writer.write(pdf_output_file)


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

import os
from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter

def make_Lab_Manuals():
    os.system("clear")
    print("Making Manuals ...")

    labno = include.global_vars.google_sheet_tab.lower()

    mak_dir_manual = (
        f"{include.global_vars.evaluation_path}/generated_{labno}_manuals"
    )
    os.makedirs(mak_dir_manual, exist_ok=True)

    pdf_dir = Path(include.global_vars.evaluation_path)
    prefix = include.global_vars.github_repo_prefix
    labs_path = str(Path(include.global_vars.evaluation_path).parent)
    print(labs_path)
    # Rubrics PDF
    rubrics_path = (
        Path(labs_path)
        / f"Rubrics"
        / "rubrics.pdf"
    )

    if not rubrics_path.exists():
        print(f"Rubrics file not found: {rubrics_path}")
        return

    rubrics_reader = PdfReader(str(rubrics_path))

    for pdf in pdf_dir.glob("*.pdf"):

        # Skip rubrics.pdf if it is in the same folder
        if pdf.name.lower() == "rubrics.pdf":
            continue

        # Rename only once
        if not pdf.name.startswith(prefix):
            new_pdf = pdf.with_name(f"{prefix}-{pdf.name}")
            pdf.rename(new_pdf)
            pdf = new_pdf

        print(f"Processing {pdf.name}")

        reader = PdfReader(str(pdf))
        writer = PdfWriter()

        total_pages = len(reader.pages)

        if total_pages == 0:
            print(f"Skipping empty PDF: {pdf.name}")
            continue

        # Create blank first page (same size as original first page)
        first_page = reader.pages[0]
        writer.add_blank_page(
            width=float(first_page.mediabox.width),
            height=float(first_page.mediabox.height),
        )

        # Copy all pages except first and last
        if total_pages > 2:
            for i in range(1, total_pages - 1):
                writer.add_page(reader.pages[i])

        # Append rubrics
        for page in rubrics_reader.pages:
            writer.add_page(page)

        # Save
        with open(pdf, "wb") as out:
            writer.write(out)

        print(f"Finished {pdf.name}")
    for pdf in pdf_dir.glob("*.pdf"):

        # Skip rubrics if you don't want to move it
        if pdf.name.lower() == "rubrics.pdf":
            continue

        destination = Path(mak_dir_manual) / pdf.name

        # Remove existing file if present
        if destination.exists():
            destination.unlink()

        shutil.copy(str(pdf), str(destination))
        print(f"Moved {pdf.name} -> {mak_dir_manual}")

    print("All PDFs processed successfully.")
    # # Check if the PDF file exists
    # if os.path.exists(source_pdf_path):
    #     # Perform the copy operation
    #     shutil.copy(source_pdf_path, mak_dir_manual)
    # current_directory = os.getcwd()
    # dir_path = include.global_vars.evaluation_path
    # #print(dir_path)
    # paths = os.listdir(dir_path)
    # #print(paths)
    # prefix =f"{include.global_vars.github_repo_prefix}-"
    
    # skip_dirs = [f"{mak_dir_manual}",f"{dir_path}/{include.global_vars.github_repo_prefix}","downloads"]
    # #print(skip_dirs)
    # for path in paths:
    #     full_path = os.path.join(dir_path, path)
    #     if os.path.isdir(full_path) and os.path.basename(full_path).startswith(prefix):
    #         print(f"{path} is a directory.")
    #         print("Processing Directory:", full_path)
    #         cpp_files = glob.glob(os.path.join(full_path, '*.cpp'))
    #         h_files = glob.glob(os.path.join(full_path, '*.h'))
    #         # Exclude test.cpp
    #         if os.path.exists(os.path.join(full_path, 'test.cpp')):
    #             cpp_files.remove(os.path.join(full_path, 'test.cpp'))

    #         # Read content from .cpp files
    #         file_contents = {}
    #         for cpp_file in cpp_files:
    #             with open(cpp_file, "r") as file:
    #                 content = file.read()
    #                 sanitized_content = sanitize_content(content)
    #                 file_contents[cpp_file] = sanitized_content

    #         # Read content from .h files
    #         for h_file in h_files:
    #             with open(h_file, "r") as file:
    #                 content = file.read()
    #                 sanitized_content = sanitize_content(content)
    #                 file_contents[h_file] = sanitized_content
    #         # Generate PDF using ReportLab
    #         pdf_path = f"{full_path}/{path}.pdf"
    #         #print(pdf_path)
    #         doc = SimpleDocTemplate(pdf_path, pagesize=letter)
    #         styles = getSampleStyleSheet()

    #         # Create a style for code blocks (Preformatted) with Times New Roman font
    #         code_style = ParagraphStyle(name='Code', parent=styles['Normal'], fontName='Times-Roman', fontSize=8.5, leading=8.5)

    #         # Create a list to hold the content
    #         formatted_content = []
    #         sorted_files = sorted(file_contents.items(), key=lambda x: x[0], reverse=True)
    #         # Add the file contents as code blocks
    #         for filename, file_content in sorted_files:
    #             filename = os.path.basename(filename).capitalize()  # Extract only the filename
    #             formatted_content.append(Paragraph(filename, styles['Heading2']))
    #             code_block = Preformatted(file_content, code_style)
    #             formatted_content.append(code_block)
    #             formatted_content.append(Paragraph("---------------------------------------------------------------", styles['Normal']))

    #         # List of files to read
    #         gtc_file = os.path.join(full_path, f"{include.global_vars.github_repo_prefix}_given_test_cases.txt")
    #         rtc_file = os.path.join(full_path, f"{include.global_vars.github_repo_prefix}_replaced_test_cases.txt")
    #         #print(gtc_file)
    #         files_to_read = [gtc_file, rtc_file]

    #         # Iterate through the files and add their content as code blocks
    #         name_to_read = ["Given Test Cases (Provisional Check): ","Replaced Test Cases (Provisional Check):"]
    #         styles = getSampleStyleSheet()
    #         #code_style = styles["Code"]
    #         for i, filename in enumerate(files_to_read):
    #             if os.path.exists(filename):
    #                 with open(filename, "r") as file:
    #                     file_content = file.read()
    #                     formatted_content.append(Paragraph(name_to_read[i], styles['Heading2']))
    #                     code_block = Preformatted(file_content, code_style)
    #                     formatted_content.append(code_block)
    #                     formatted_content.append(Paragraph("---------------------------------------------------------------", styles['Normal']))
    #             else:
    #                 formatted_content.append(Paragraph(name_to_read[i], styles['Heading2']))
    #                 formatted_content.append(Paragraph("None", styles['Normal']))
    #         # Build the PDF document
    #         doc.build(formatted_content)

    #         print("PDF document saved:", pdf_path)
    #         destination_dir = f"{include.global_vars.evaluation_path}/generated_{labno}_manuals"
    #         # Move the PDF file to the destination directory
    #         shutil.move(pdf_path, os.path.join(destination_dir, os.path.basename(pdf_path)))
    #         print("PDF file moved to:", destination_dir)
    #     else:
    #         print(f"{path} is not a directory. Skipping execution.")
    # # Example usage:
    # input_path = f"{include.global_vars.evaluation_path}/generated_{labno}_manuals/{labno}.pdf"
    # last_page_name=f"{include.global_vars.evaluation_path}/generated_{labno}_manuals/rubrics.pdf"
    # front_page_name=f"{include.global_vars.evaluation_path}/generated_{labno}_manuals/front.pdf"

    # try:
    #     in_path = include.global_vars.evaluation_path
    #     parent_path = os.path.dirname(in_path)

    #     # Find any PDF in the "Rubrics" folder
    #     rubrics_folder = os.path.join(parent_path, "Rubrics")
    #     pdf_files = glob.glob(os.path.join(rubrics_folder, "*.pdf"))

    #     # Construct the destination directory
    #     des_rub_directory = os.path.join(
    #         include.global_vars.evaluation_path,
    #         f"generated_{include.global_vars.evaluation_name.lower()}_manuals"
    #     )

    #     # Ensure the destination directory exists
    #     os.makedirs(des_rub_directory, exist_ok=True)

    #     # Try copying the first found PDF
    #     if pdf_files:
    #         rub_path = pdf_files[0]  # Use the first .pdf file found
    #         try:
    #             shutil.copy(rub_path, des_rub_directory)
    #             print(f"Rubrics is copied from {rub_path} to {des_rub_directory}")
    #         except FileNotFoundError as e:
    #             print(f"Error: {e}")
    #         except Exception as e:
    #             print(f"An unexpected error occurred: {e}")
    #     else:
    #         print("No PDF file found in the Rubrics folder.")
        # remove_last_page_and_save(input_path,last_page_name)
        # #print(f"Last page is removed from {labno}.pdf")
        # append_lab_pdf_in_front(input_path, f"{include.global_vars.github_repo_prefix}",mak_dir_manual)
        # print(f"Manual is made with no last page")
        # append_rubrics_to_prefix(f"{include.global_vars.github_repo_prefix}", mak_dir_manual, last_page_name)
        # print(f"Removing front page")
        # remove_first_page_from_all_pdfs(f"{include.global_vars.github_repo_prefix}", mak_dir_manual)
        # print(f"Appending front page")
        # prepend_front_page_to_all_pdfs(f"{include.global_vars.github_repo_prefix}", mak_dir_manual)
        # print("Complete lab manuals created successfully")
    # except Exception as e:
    #     print("Try Again Path is not set")
    #     print(e)
    # print("")

############################ Making Blank Manuals Ended #################


from PyPDF2 import PdfWriter, PdfReader
import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors, fonts
from reportlab.lib.colors import Color
import math

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors


def draw_on_front_page(coordinates, gt_username, gt_user_path, lab_title, lab_no):
    with open("config.json", 'r') as file:
        # Read JSON data
        data = json.load(file)
        
    # Extract values from include.global_vars
    semester = f'{include.global_vars.semester}{include.global_vars.year}'      # e.g., 'Spring2025'
    course_code = include.global_vars.course_code.lower()  # e.g., 'se102'
    # Access course_instructor
    course_instructor = data['semesters'][semester][course_code]['course_instructor']    
    batch = data['semesters'][f'{semester}'][f'{course_code}']['batch']
    session = data['semesters'][f'{semester}'][f'{course_code}']['session']

    course_name = data['semesters'][f'{semester}'][f'{course_code}']['course_name']
    department_name = data['semesters'][f'{semester}'][f'{course_code}']['department_name']

    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    width, height = A4

    # ========== SECTION 1: Department Header ==========
    can.setFillColor(colors.lightblue)
    can.rect(50, height - 130, width - 100, 25, fill=True, stroke=True)
    can.setFillColor(colors.black)
    can.setFont("Times-Bold", 18)
    can.drawCentredString(width / 2, height - 122, f"{department_name} - ITU")

    can.setFillColor(colors.white)
    can.rect(50, height - 155, width - 100, 25, fill=False, stroke=True)
    can.setFillColor(colors.black)
    can.setFont("Times-Bold", 18)
    assessment_name = include.global_vars.google_sheet_tab [:3]
    if assessment_name == 'Lab':
        can.drawCentredString(width / 2, height - 147, f"{course_code.upper()}L: {course_name} Lab")
    else:
        can.drawCentredString(width / 2, height - 147, f"{course_code.upper()}T: {course_name}")

    # ========== SECTION 2: Instructor Info Table ==========
    x1, y1, post_date = coordinates[0]
    x2, y2, reg_num = coordinates[1]
    x3, y3, name_ = coordinates[2]
    x4, y4, chec_date = coordinates[3]
    x5, y5, lab_eng = coordinates[4]
    x6, y6, total = coordinates[5]
    total = round(float(total), 2)

    info_data = [
        [f"Course Instructor: {course_instructor}", f"Dated: {post_date}"],
        [f"TA/Lab Eng: {lab_eng}", f"Semester: {include.global_vars.semester} {include.global_vars.year}"],
        [f"Session: {session}", f"Batch: {batch}"]
    ]
    info_table = Table(info_data, colWidths=[245, 250])
    info_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("FONTNAME", (0, 0), (-1, -1), "Times-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("LEFTPADDING", (0, 0), (-1, -1), 13),
        ("RIGHTPADDING", (0, 0), (-1, -1), 13),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    info_table.wrapOn(can, width, height)
    info_table.drawOn(can, 50, height - 280)

    # ========== SECTION 3: Lab Title ==========
    can.setFont("Times-Bold", 14)
    can.drawCentredString(width / 2, height - 450, f"{lab_no}. {lab_title}")

    # ========== SECTION 4: Student Table ==========
    student_table_data = [["Name", "Roll number", "Obtained Marks/35"], [name_, reg_num, str(total)]]

    # Determine color based on total
    try:
        total_value = float(total)
        color = colors.green if total_value > 17.5 else colors.red
    except:
        color = colors.red  # fallback if total is not a number

    student_table = Table(student_table_data, colWidths=[180, 180, 140])
    student_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("FONTNAME", (0, 0), (-1, -1), "Times-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 11),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("LEFTPADDING", (0, 0), (-1, -1), 13),
        ("RIGHTPADDING", (0, 0), (-1, -1), 13),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),

        # Conditional color only on the marks cell (2nd row, 3rd column)
        ("TEXTCOLOR", (2, 1), (2, 1), color),
    ]))

    student_table.wrapOn(can, width, height)
    student_table.drawOn(can, 50, height - 680)

    # ========== SECTION 5: Checked On & Signature ==========
    can.setFont("Times-Roman", 12)
    can.drawRightString(width - 50, height - 735, "Checked on: ________________________")
    can.drawRightString(width - 50, height - 770, "Signature: __________________________")

    # ========== SECTION 6: Extra Overlay via Coordinates ==========

    can.setFont("Times-Bold", 10)
    can.drawString(x4, y4, str(chec_date))

    can.setFillColor(colors.red)
    can.drawString(x5, y5, str(lab_eng))

    can.save()

    # ========== SECTION 7: Merge with existing ==========
    packet.seek(0)
    new_pdf = PdfReader(packet)
    existing_pdf = PdfReader(open(f"{gt_user_path}-{gt_username}.pdf", "rb"))

    output = PdfWriter()
    page = existing_pdf.pages[0]
    page.merge_page(new_pdf.pages[0])
    output.add_page(page)

    for page_num in range(1, len(existing_pdf.pages)):
        output.add_page(existing_pdf.pages[page_num])

    with open(f"{gt_user_path}-{gt_username}_front.pdf", "wb") as output_stream:
        output.write(output_stream)

        
def draw_on_rubrics_page(coordinates_r, plag, chec_comm, plag_comm, ta_comm, gt_username, gt_user_path):
    packet = io.BytesIO()
    print("IN BACK")
    can = canvas.Canvas(packet, pagesize=letter)
    can.setFont("Times-Bold", 11)  # Change font and size as needed
    # can.drawString(55, 255, "Script Comments: ")
    # can.setFont("Times-Bold", 10)  # Change font and size as needed
    # # Split the string at the commas and take the first two parts
    # can.setFillColor(colors.green)
    # can.drawString(145, 255, chec_comm)
    # can.setFont("Times-Bold", 11)  # Change font and size as needed
    can.setFillColor(colors.black)
    # can.drawString(55, 225, "Plagiarism: ")
    # can.setFont("Times-Bold", 10)  # Change font and size as needed
    # can.setFillColor(colors.red)
    # can.drawString(113, 225, plag)
    can.setFont("Times-Bold", 11)  # Change font and size as needed
    can.setFillColor(colors.black)
    # can.drawString(55, 195, "Plagiarism Comments: ")
    # can.setFont("Times-Bold", 10)  # Change font and size as needed
    # if pd.notna(plag_comm) and str(plag_comm).strip():
    #     can.setFillColor(colors.green)
    #     can.drawString(165, 195, str(plag_comm).strip())
    # can.setFont("Times-Bold", 11)  # Change font and size as needed
    # can.setFillColor(colors.black)
    # can.drawString(55, 165, "Lab Eng/TA Comments: ")
    # can.setFont("Times-Bold", 10)  # Change font and size as needed
    # can.setFillColor(colors.green)
    # can.drawString(175, 165, ta_comm)
    # can.setFont("Times-Bold", 11)  # Change font and size as needed
    print(coordinates_r)
    
    for x, y, value in coordinates_r:
        try:
            if math.isnan(float(value)):
                value = 0  # Convert NaN to 0
            if float(value) > 2.5:
                can.setFillColor(colors.green)
            else:
                can.setFillColor(colors.red)
        except ValueError:
            can.setFillColor(colors.red)
        #print(x, y, value)
        can.drawString(x, y, str(value))

    can.save()

    # Move to the beginning of the StringIO buffer
    packet.seek(0)

    # Create a new PDF with Reportlab
    new_pdf = PdfReader(packet)
    
    # Read your existing PDF
    existing_pdf = PdfReader(open(f"{gt_user_path}-{gt_username}_front.pdf", "rb"))
    
    output = PdfWriter()
    # Add each page of the existing PDF to the new PDF
    for page_num in range(len(existing_pdf.pages)-1):  # Skip the last page of the existing PDF
        output.add_page(existing_pdf.pages[page_num])

    # Add the last page of the new PDF (with drawn content) to the new PDF
    page = existing_pdf.pages[-1]
    page.merge_page(new_pdf.pages[0])
    output.add_page(page)
    os.remove(f"{gt_user_path}-{gt_username}_front.pdf")
    # Finally, write "output" to a real file
    with open(f"{gt_user_path}-{gt_username}_marked.pdf", "wb") as output_stream:
        output.write(output_stream)

def best_least_average(gt_user_path):
    try:
        df = pd.read_csv(f'{include.global_vars.evaluation_path}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals/{include.global_vars.google_sheet_tab.lower()}.csv', skiprows=7)
        # rate through DataFrame columns
        #print(df.columns )   
        # Assuming 'Unnamed: 8' is the column for total scaled marks
        df['10'] = pd.to_numeric(df['10'], errors='coerce').fillna(0)

        # Filter out students with marks greater than 0
        df_filtered = df[df['10'] > 0]

        # Check the filtered data
        #print("Filtered DataFrame:")
        #print(df_filtered)

        # Find the student with the highest marks
        best_student = df_filtered.loc[df_filtered['10'].idxmax()]
        print("")
        print(f"Best student GitHub username: {best_student['Github Username']}")

        # Find the student with the lowest marks
        least_student = df_filtered.loc[df_filtered['10'].idxmin()]
        print(f"Least student GitHub username: {least_student['Github Username']}")

        # Check if df_filtered is not empty before proceeding
        if not df_filtered.empty:
            # Calculate average marks
            average_marks = df_filtered['10'].mean()

            # Find the closest student to the average marks
            if len(df_filtered) > 0:
                closest_to_average_idx = (df_filtered['10'] - average_marks).abs().idxmin()
                closest_to_average_student = df_filtered.loc[closest_to_average_idx, 'Github Username']
                print(f"Closest to average student: {closest_to_average_student}")
            else:
                print("No students found matching criteria.")

        # Display the results
        best_username = best_student['Github Username']
        least_username = least_student['Github Username']
        average_username = closest_to_average_student
        ev_path = include.global_vars.evaluation_path
        doc_directory = os.path.dirname(ev_path)   
        #print(doc_directory)
        # Create directory if it doesn't exist
        doc_mov_directory = os.path.join(doc_directory, 'Documentation')
        os.makedirs(doc_mov_directory, exist_ok=True)
        #print(doc_mov_directory)
        filenames_to_find = [
            f"{include.global_vars.github_repo_prefix}-{best_username}_marked.pdf",
            f"{include.global_vars.github_repo_prefix}-{least_username}_marked.pdf",
            f"{include.global_vars.github_repo_prefix}-{average_username}_marked.pdf",
            f"{include.global_vars.evaluation_name.lower()}.pdf"
        ]    
        #print(filenames_to_find[0])
        pdf_directory = f'{include.global_vars.evaluation_path}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals'
        #print(pdf_directory)
        # Iterate through each filename to find and move
        for filename in filenames_to_find:
            # Search for the file in the PDF directory
            for root, dirs, files in os.walk(pdf_directory):
                if filename in files:
                    # Construct source and destination paths
                    source_path = os.path.join(root, filename)

                try:
                    # Copy the file to the destination directory
                    shutil.copy(source_path, doc_mov_directory)
                    print("")
                    print(f"Copied {filename} to {doc_mov_directory}")
                # Determine the type of user and rename accordingly
                    if best_username in filename:
                        new_filename = filename.replace(f"{include.global_vars.github_repo_prefix}-{best_username}_marked.pdf", f'{include.global_vars.google_sheet_tab.lower()}_highest.pdf')
                    elif least_username in filename:
                        new_filename = filename.replace(f"{include.global_vars.github_repo_prefix}-{least_username}_marked.pdf", f'{include.global_vars.google_sheet_tab.lower()}_least.pdf')
                    elif average_username in filename:
                        new_filename = filename.replace(f"{include.global_vars.github_repo_prefix}-{average_username}_marked.pdf", f'{include.global_vars.google_sheet_tab.lower()}_average.pdf')
                    else:
                        new_filename = filename.replace('_marked', '')  # Remove _marked if not matched

                    # Rename the file in the destination directory
                    new_doc_mov_directory = os.path.join(doc_mov_directory, filename)
                    new_destination_path = os.path.join(doc_mov_directory, new_filename)
                    #print(new_destination_path)
                    #print(new_doc_mov_directory)
                    os.rename(new_doc_mov_directory, new_destination_path)
                    #print(f"Renamed {filename} to {new_filename}")
                    
                except Exception as e:
                    print(f"Error copying or renaming {filename}: {e}")

        print("All PDF Files has been moved")
        print("")
    except Exception as e:
        print(f"Error")
        print(e)

####Google sheet connection
def student_manuals(gt_username, gen_manuals_dir):
    #print(f'{include.global_vars.evaluation_path}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals/{include.global_vars.google_sheet_tab.lower()}.csv')
    data = pd.read_csv(f'{include.global_vars.evaluation_path}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals/{include.global_vars.google_sheet_tab.lower()}.csv', skiprows=0)
    # rate through DataFrame columns
    #print("dfd"+data)
    try:
        result = data[data['4'] == gt_username]
        #print(result)
        #Front
        post_date = data.at[3, '1']
        #print("Post Date: "+result)
        name = result['2'].values[0]
        #print("Name: "+result)
        user = name
        reg_num = result["1"].values[0].lower()
        #print("Reg Num: "+result)
        chec_date = data.at[4, '1']
        #print("CheckD: "+result)
        lab_eng = data.at[5, '1']
        total = result["6"].values[0]
        lab_title = data.at[1, '1']
        lab_no = data.at[1, '0']
        total = round(float(total), 2)
        assessment_name = include.global_vars.google_sheet_tab [:3]
        # print("DFDFD"+ assessment_name)
        if assessment_name == 'Lab':
            coordinates_front = [
            (345, 622, post_date),
            (326, 165, reg_num),
            (150, 165, name),
            (425, 110, chec_date),
            (425, 75, lab_eng),
            (465, 165, total)
            ]
            #Rubric for lab
            real_of_exp = round(float(result['10'].values[0]), 1)
            conduct_exp = round(float(result['11'].values[0]), 1)
            comp_use = round(float(result['12'].values[0]), 1)
            team_work = round(float(result['15'].values[0]), 2)
            lab_rules = round(float(result['16'].values[0]), 1)
            data_coll = round(float(result['17'].values[0]), 1)
            data_analysis = round(float(result['18'].values[0]), 1)
            plag = result['19'].values[0]
            chec_comm = result['20'].values[0]
            plag_comm = result['21'].values[0]
            ta_comm = result['22'].values[0]
            total = result['6'].values[0]
            total = round(float(total), 2)
            # DSD LAB /OS
            # coordinates_rubrics = [
            # (525, 620, real_of_exp),
            # (525, 370, comp_use),
            # (525, 410, data_analysis),
            # (525, 560, conduct_exp),
            # (525, 366, team_work),
            # (525, 290, lab_rules),
            # (525, 520, data_coll),
            # (525, 273, total)
            # ]
            # COA
            coordinates_rubrics = [
            (525, 640, real_of_exp),
            (525, 550, team_work),
            (525, 275, data_analysis),
            (525, 495, conduct_exp),
            (525, 184, comp_use),
            (525, 418, lab_rules),
            (525, 355, data_coll),
            (525, 145, total)
            ]
            

        else:
            coordinates_front = [
            (345, 606, post_date),
            (326, 165, reg_num),
            (150, 165, name),
            (410, 115, chec_date),
            (410, 85, lab_eng),
            (465, 165, total)
            ]
            #Rubric for assignment
            real_of_exp = round(float(result['10'].values[0]), 1)
            conduct_exp = round(float(result['11'].values[0]), 1)
            comp_use = round(float(result['15'].values[0]), 1)
            team_work = round(float(result['12'].values[0]), 2)
            lab_rules = round(float(result['16'].values[0]), 1)
            data_coll = round(float(result['17'].values[0]), 1)
            data_analysis = round(float(result['18'].values[0]), 1)
            plag = result['19'].values[0]
            chec_comm = result['20'].values[0]
            plag_comm = result['21'].values[0]
            ta_comm = result['22'].values[0]
            total = result['6'].values[0]
            total = round(float(total), 2)

            coordinates_rubrics = [
            (525, 620, real_of_exp),
            (525, 520, team_work),
            (525, 325, data_analysis),
            (525, 560, conduct_exp),
            (525, 480, comp_use),
            (525, 435, lab_rules),
            (525, 380, data_coll),
            (525, 295, total)
            ]

        print("1. Realisation of Experiment: ", real_of_exp)
        print("2. Conducting Experiment: ", conduct_exp)
        print("3. Teamwork:  ", team_work)
        print("4. Computer Use: ", comp_use)
        print("5. Laboratory Safety and Disclipinary Rules: ", lab_rules)
        print("6. Data Collection: ", data_coll)
        print("7. Data Analysis: ", data_analysis)
        print("Plagiarism: ", plag)
        print("Comments/Plagiarism Match: ", chec_comm)
        print("Total: ", total)

        prefix = include.global_vars.github_repo_prefix
        gt_user_path = os.path.join(gen_manuals_dir , prefix)
        #print(gt_user_path)
        draw_on_front_page(coordinates_front, gt_username, gt_user_path, lab_title, lab_no)
        print("FRONT DONE")
        draw_on_rubrics_page(coordinates_rubrics, plag, chec_comm, plag_comm, ta_comm, gt_username, gt_user_path)
        print("RUBRICS DONE")
        
    except Exception as e:
        print(f"User does not exist!!")
        print(e)

#**************Database Connection Eastablishing*******************
import json
import requests
def download_tab_as_csv(api_url, tab_name, output_file):
    # Define parameters for the request
    params = {
        "tab": tab_name,
        "valueRenderOption": "FORMATTED_VALUE",
        "dateTimeRenderOption": "FORMATTED_STRING"
    }
    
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
import re
def mark_generated_Lab_Manuals():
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

    # Step 1: Read the CSV and extract usernames from column index 4 (i.e., 5th column)
    csv_path = f'{include.global_vars.evaluation_path}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals/{include.global_vars.google_sheet_tab.lower()}.csv'
    data = pd.read_csv(csv_path, skiprows=0)
    # Extract usernames and remove NaNs (if any)
    all_usernames = data.iloc[:, 4].dropna().astype(str).str.strip().tolist()

    # Step 2: Initialize a set to track generated usernames
    generated_usernames = set()
    count = 0
    # Step 3: Loop through paths and track generated usernames
    for path in paths:
        if path.startswith(include.global_vars.github_repo_prefix):
            variable_name_without_prefix = path.removeprefix(f"{include.global_vars.github_repo_prefix}-")
            gt_username = variable_name_without_prefix[:-4].strip()
            #print(gt_username)
            generated_usernames.add(gt_username)
            count += 1

            student_manuals(gt_username, gen_manuals_dir)  # for lab
            # student_manuals_assignments(gt_username, gen_manuals_dir)  # for assignment
    
    # Step 4: Find missing usernames
    excluded = {"Github", "Github Username", "4"}
    missing_usernames = [uname for uname in all_usernames if uname not in generated_usernames and uname not in excluded]

    # Step 5: Print summary
    assessment_name = include.global_vars.google_sheet_tab[:3]
    print("")
    print("")
    print(f'Total Student Manuals Created: {count}')
    print(f'Total Students in CSV: {len(all_usernames)-1}')
    print(f'Students with Missing Manuals ({len(missing_usernames)}):\n{missing_usernames}')
    print("")
    print("")
    #print(assessment_name)
    if assessment_name == 'Lab':
        user_input = input("Do you want to move the generated manuals? (yes/y to continue): ").strip().lower()
        if user_input in ['yes', 'y']:
            # Source directory
            source_dir = gen_manuals_dir
            # Destination directory
            destination_dir = f'semesters/{include.global_vars.semester}{include.global_vars.year}/{include.global_vars.course_code}/Lab_Manual/labs'
            manual_dest_dir = f'{destination_dir}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals/'
            # Check if the destination directory already exists
            if os.path.exists(manual_dest_dir):
                # Remove the existing destination directory
                shutil.rmtree(manual_dest_dir)

            # Copy the source directory to the destination
            shutil.move(source_dir, destination_dir)

            print(f"Moved '{source_dir}' to '{destination_dir}' and overwrote existing directory")
        else:
            print("Operation cancelled.")

    else:
        user_input = input("Do you want generate Best Average and Least? (yes/y to continue): ").strip().lower()
        if user_input in ['yes', 'y']:
            prefix = include.global_vars.github_repo_prefix
            gt_user_path = os.path.join(gen_manuals_dir , prefix)
            best_least_average(gt_user_path)
        else:
            print("Operation cancelled.")


def rename_folders():
    print(include.global_vars.evaluation_path)
    # Get all items in the current working directory
    old_prefix = input("Enter old prefix: ")
    new_prefix = input("Enter new prefix: ")
    path = include.global_vars.evaluation_path
    for name in os.listdir(path):
        full_old = os.path.join(path, name)
        if os.path.isdir(full_old) and name.startswith(old_prefix):
            new_name = name.replace(old_prefix, new_prefix, 1)
            full_new = os.path.join(path, new_name)
            os.rename(full_old, full_new)
            print(f"Renamed: {name} → {new_name}")