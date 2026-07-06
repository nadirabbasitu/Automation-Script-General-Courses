import os #python built in
from docx import Document
import include.global_vars
import glob
import subprocess #python built in 
import shutil #python built in
import PyPDF2
from PyPDF2 import PdfReader, PdfWriter, PdfMerger
import pandas as pd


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

def make_lab_assignments():
    os.system('clear')
    print("Making Assignment Manuals ...")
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
    else:
        # Construct the source DOCX file path
        source_docx_path = os.path.join(include.global_vars.evaluation_path, include.global_vars.github_repo_prefix, f'{labno}.docx')
        # Check if the DOCX file exists
        if os.path.exists(source_docx_path):
            # Convert DOCX to PDF using wordtopdf.exe
            converted_pdf_path = os.path.join(include.global_vars.evaluation_path, f'{labno}.pdf')  # Change temp_dir to your temporary directory
            subprocess.run(['libreoffice', '--headless', '--convert-to', 'pdf', source_docx_path, '--outdir', os.path.dirname(converted_pdf_path)])
            print("PDF document saved:", pdf_path)
            # Perform the copy operation
            shutil.copy(converted_pdf_path, mak_dir_manual)
            # Remove the temporary PDF file
            #os.remove(converted_pdf_path)
        else:
            print(f"Neither {labno}.pdf nor {labno}.docx exists.")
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
            name_to_read = ["Given Test Cases: ","Replaced Test Cases"]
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

    # Example usage:
    input_path = f"{include.global_vars.evaluation_path}/generated_{labno}_manuals/{labno}.pdf"
    last_page_name=f"{include.global_vars.evaluation_path}/generated_{labno}_manuals/rubrics.pdf"
    print(input_path)
    try:
        extract_last_page(input_path, last_page_name)
        print("Last page is extracted successfully")
        remove_last_page_and_save(input_path, last_page_name)
        print(f"Last page is removed from {labno}.pdf")
        append_lab_pdf_in_front(input_path, f"{include.global_vars.github_repo_prefix}",mak_dir_manual)
        print(f"Manual is made with no last page")
        append_rubrics_to_prefix(f"{include.global_vars.github_repo_prefix}", mak_dir_manual, last_page_name)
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
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors, fonts
from reportlab.lib.colors import Color

def draw_on_front_page(coordinates, gt_username, gt_user_path):
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=letter)
    # Accessing values from the coordinates list
    x1, y1, post_date = coordinates[0]
    x2, y2, reg_num = coordinates[1]
    x3, y3, name = coordinates[2]
    x4, y4, chec_date = coordinates[3]
    x5, y5, lab_eng = coordinates[4]
    x6, y6, total = coordinates[5]
    total = round(float(total), 2)
    #print(lab_eng)
    # Drawing text on the canvas
    can.setFont("Times-Bold", 10)  # Change font and size as needed
    can.drawString(x1, y1, str(post_date))  # Convert post_date to string
    can.drawString(x2, y2, str(reg_num))
    can.drawString(x3, y3, str(name))
    can.drawString(x4, y4, str(chec_date))
    if float(total) > 2.5:
        can.setFillColor(colors.green)
    else:
        can.setFillColor(colors.red)
    can.drawString(x6, y6, f"{total:.2f}")  # Convert total to string
    can.setFillColor(colors.black)
    
    can.drawString(x5, y5, str(lab_eng))
    can.setFont("Times-Bold", 11)  # Change font and size as needed
    can.save()

    # Move to the beginning of the StringIO buffer
    packet.seek(0)

    # Create a new PDF with Reportlab
    new_pdf = PdfReader(packet)
    
    # Read your existing PDF
    existing_pdf = PdfReader(open(f"{gt_user_path}-{gt_username}.pdf", "rb"))
    
    output = PdfWriter()
    page = existing_pdf.pages[0]
    page.merge_page(new_pdf.pages[0])
    output.add_page(page)
    # Add each page of the existing PDF to the new PDF
    for page_num in range(1,len(existing_pdf.pages)):  # Skip the last page of the existing PDF
        output.add_page(existing_pdf.pages[page_num])
    # Finally, write "output" to a real file
    with open(f"{gt_user_path}-{gt_username}_front.pdf", "wb") as output_stream:
        output.write(output_stream)
def draw_on_rubrics_page(coordinates_r, plag, chec_comm, gt_username, gt_user_path):
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=letter)
    can.setFont("Times-Bold", 11)  # Change font and size as needed
    can.drawString(55, 255, "Comments/Plagiarism Match: ")
    can.setFont("Times-Bold", 10)  # Change font and size as needed
    can.setFillColor(colors.red)
    can.drawString(200, 255, chec_comm)
    can.setFont("Times-Bold", 11)  # Change font and size as needed
    can.setFillColor(colors.black)
    can.drawString(55, 225, "Plagiarism: ")
    can.setFont("Times-Bold", 10)  # Change font and size as needed
    can.setFillColor(colors.red)
    can.drawString(115, 225, plag)
    can.setFont("Times-Bold", 11)  # Change font and size as needed
    #print(coordinates_r)
    
    for x, y, value in coordinates_r:
        if float(value) > 2.5:
            can.setFillColor(colors.green)
        else:
            can.setFillColor(colors.red)
        #print(x, y, value)
        can.drawString(x, y, value)
    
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
####Google sheet connection
def student_manuals(gt_username, gen_manuals_dir):
    
    data = pd.read_csv(f'{include.global_vars.evaluation_path}/generated_{include.global_vars.google_sheet_tab.lower()}_manuals/{include.global_vars.google_sheet_tab.lower()}.csv', skiprows=4)
    # Ite
    # rate through DataFrame columns
    #print(data.columns)
    try:
        result = data[data['Github Username'] == gt_username]
        #print("Rubrics Marks")
        #Front
        post_date = data.at[0, 'Unnamed: 1']
        name = result['CLOs'].values[0]
        user = name
        reg_num = result["Unnamed: 1"].values[0].lower()
        chec_date = post_date
        lab_eng = data.at[1, 'Unnamed: 1']
        total = result["Unnamed: 9"].values[0]
        total = round(float(total), 2)
        #print("Post Date: ", name)
        coordinates_front = [
            (345, 622, post_date),
            (326, 165, reg_num),
            (150, 165, name),
            (410, 115, chec_date),
            (410, 85, lab_eng),
            (465, 165, total)
        ]
        #Rubric
        real_of_exp = round(float(result['CLO1'].values[0]), 1)
        conduct_exp = round(float(result['CLO1.1'].values[0]), 1)
        comp_use = round(float(result['CLO2'].values[0]), 1)
        team_work = round(float(result['CLO3'].values[0]), 2)
        lab_rules = round(float(result['CLO3.1'].values[0]), 1)
        data_coll = round(float(result['CLO3.2'].values[0]), 1)
        data_analysis = round(float(result['CLO4'].values[0]), 1)
        plag = result['Unnamed: 20'].values[0]
        chec_comm = result['Unnamed: 21'].values[0]
        total = result["Unnamed: 9"].values[0]
        total = round(float(total), 2)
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

        coordinates_rubrics = [
            (525, 620, real_of_exp),
            (525, 520, comp_use),
            (525, 325, data_analysis),
            (525, 560, conduct_exp),
            (525, 480, team_work),
            (525, 435, lab_rules),
            (525, 380, data_coll),
            (525, 295, total)
        ]
        #print(os.getcwd())
        prefix = include.global_vars.github_repo_prefix
        gt_user_path = os.path.join(gen_manuals_dir , prefix)
        #print(gt_user_path)
        draw_on_front_page(coordinates_front, gt_username, gt_user_path)
        draw_on_rubrics_page(coordinates_rubrics, plag, chec_comm, gt_username, gt_user_path)
    except Exception as e:
        print(f"User does not exist!!")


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
            print(f"CSVvv downloaded successfully: {output_file}")
        else:
            # Print error details
            print(f"Failed to download CSV. Status code: {response.status_code}")
            print("Response text:", response.text)

    except Exception as e:
        print(f"An error occurred: {e}")

def mark_generated_Lab_Manuals():
    global sheet_instance, file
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
    
    for path in paths:
        if path.startswith(include.global_vars.github_repo_prefix):
            #print(path)
            # Remove the prefix using str.removeprefix()
            variable_name_without_prefix = path.removeprefix(f"{include.global_vars.github_repo_prefix}-")
            #print(variable_name_without_prefix[:-4])  # Output: "variable"
            gt_username = variable_name_without_prefix[:-4]
            student_manuals(gt_username, gen_manuals_dir)
    
