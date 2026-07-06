import os
import shutil #python built in
import pandas as pd
from PyPDF2 import PdfMerger
from glob import glob
import include.global_vars
import requests
def best_least_average(gt_user_path):
    
    df = pd.read_csv(f'semesters/{include.global_vars.semester}{include.global_vars.year}/{include.global_vars.course_code}/Lab_Manual/Complete_Lab_Manual/labs.csv', skiprows=8)
    # rate through DataFrame columns
    #print(df.columns )   
    # Assuming 'Unnamed: 8' is the column for total scaled marks
    df['60'] = pd.to_numeric(df['60'], errors='coerce').fillna(0)

    # Filter out students with marks greater than 0
    df_filtered = df[df['60'] > 0]

    # Check the filtered data
    #print("Filtered DataFrame:")
    #print(df_filtered)

    # Find the student with the highest marks
    best_student = df_filtered.loc[df_filtered['60'].idxmax()]
    print("")
    print(f"Best student GitHub username: {best_student['Github Username']}")

    # Find the student with the lowest marks
    least_student = df_filtered.loc[df_filtered['60'].idxmin()]
    print(f"Least student GitHub username: {least_student['Github Username']}")

    # Check if df_filtered is not empty before proceeding
    if not df_filtered.empty:
        # Calculate average marks
        average_marks = df_filtered['60'].mean()

        # Find the closest student to the average marks
        if len(df_filtered) > 0:
            closest_to_average_idx = (df_filtered['60'] - average_marks).abs().idxmin()
            closest_to_average_student = df_filtered.loc[closest_to_average_idx, 'Github Username']
            print(f"Closest to average student: {closest_to_average_student}")
        else:
            print("No students found matching criteria.")

    # Display the results
    best_username = best_student['Github Username']
    least_username = least_student['Github Username']
    average_username = closest_to_average_student
    ev_path = gt_user_path
    doc_directory = include.global_vars.course_code  
    #print(doc_directory)
    # Create directory if it doesn't exist
    doc_mov_directory = os.path.join(doc_directory, 'Documentation')
    os.makedirs(doc_mov_directory, exist_ok=True)
    #print(doc_mov_directory)
    filenames_to_find = [
        f"{best_username}_lab_manual.pdf",
        f"{least_username}_lab_manual.pdf",
        f"{average_username}_lab_manual.pdf"
    ]    
    #print(filenames_to_find[0])
    pdf_directory = gt_user_path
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
                    new_filename = filename.replace(f"{best_username}_lab_manual.pdf", 'complete_lab_manual_highest.pdf')
                elif least_username in filename:
                    new_filename = filename.replace(f"{least_username}_lab_manual.pdf", 'complete_lab_manual_least.pdf')
                elif average_username in filename:
                    new_filename = filename.replace(f"{average_username}_lab_manual.pdf", 'complete_lab_manual_average.pdf')
                else:
                    new_filename = filename.replace('_lab_manual', '')  # Remove _marked if not matched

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


def merge_lab_manual(gt_username, lab_manual_folder, output_folder):
    # Read username from file
    #with open(username_file, 'r') as file:
        #username = file.read().strip()
    username = gt_username
    # Initialize PDF merger
    merger = PdfMerger()
    # Iterate through lab directories
    for lab_num in range(0, 23):
        lab_folder = os.path.join(lab_manual_folder, f"generated_lab{lab_num}_manuals")
        #print(lab_folder)
        # Check if the lab directory exists
        if os.path.isdir(lab_folder):
            # Use glob to find files matching the pattern '*username_marked.pdf'
            files = glob(os.path.join(lab_folder, f"*{username}_marked.pdf"))
            # Iterate through found files and append them to the merger
            for file in files:
                try:
                    merger.append(file)
                except Exception as e:
                    print(f"Error appending file {file}: {e}")

    # Output merged PDF to the specified folder
    output_path = os.path.join(output_folder, f"{username}_lab_manual.pdf")
    with open(output_path, 'wb') as output_file:
        merger.write(output_file)
    print(f"Merged lab manuals saved to: {output_path}")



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

import os
def make_complete_labmanuals(selected_semester, selected_course_code):
    base_path = f"semesters/{include.global_vars.semester}{include.global_vars.year}/{include.global_vars.course_code}/Lab_Manual/labs/"
    output_folder = f"semesters/{include.global_vars.semester}{include.global_vars.year}/{include.global_vars.course_code}/Lab_Manual/Complete_Lab_Manual"  # Folder to store the merged PDF
    os.makedirs(output_folder, exist_ok=True)
    # Example usage
    data = pd.read_csv(f'{base_path}generated_lab0_manuals/title.csv', skiprows=0)
    # rate through DataFrame columns
    print(data.columns )
    result = data[data['4'].notnull()]
    result_length = len(result)
    title_pdf_path = f"{base_path}generated_lab0_manuals/title.pdf"
    print("Length of result:", result_length-1)

    for i in range(1, result_length):
        gt_username = result.values[i][4]
        lab_manual_folder = f"semesters/{include.global_vars.semester}{include.global_vars.year}/{include.global_vars.course_code}/Lab_Manual/labs"  # Folder containing lab directories
        output_folder = f"semesters/{include.global_vars.semester}{include.global_vars.year}/{include.global_vars.course_code}/Lab_Manual/Complete_Lab_Manual"  # Folder to store the merged PDF
        merge_lab_manual(gt_username, lab_manual_folder, output_folder)
    print("I am Establishing Connection to Google Sheet")
    print("The purpose is to get Data from Google Sheet")
    try:
        with open('config.json', 'r') as file:
            config = json.load(file)
        # Access the 'semesters' dictionary
        semesters = config.get('semesters', {})
        API_URL = semesters[selected_semester][selected_course_code]["google_sheet_url_lab"]
        TAB_NAME = "Labs"  # Replace with your tab name
        OUTPUT_FILE = f"semesters/{include.global_vars.semester}{include.global_vars.year}/{include.global_vars.course_code}/Lab_Manual/Complete_Lab_Manual/labs.csv"
        download_tab_as_csv(API_URL, TAB_NAME, OUTPUT_FILE)
    except Exception as e:
        print(f"Error: {e}")
    user_input = input("Do you want generate Best Average and Least? (yes/y to continue): ").strip().lower()
    if user_input in ['yes', 'y']:
        gt_user_path = f"semesters/{include.global_vars.semester}{include.global_vars.year}/{include.global_vars.course_code}/Lab_Manual/Complete_Lab_Manual"
        best_least_average(gt_user_path)
    else:
        print("Operation cancelled.")
    
