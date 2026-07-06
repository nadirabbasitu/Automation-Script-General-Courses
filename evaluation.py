# Importing libraries
import os
import json
import requests

# Importing functions from separate files

import include.local_structure_creation
import include.download_git_repositories
import include.automatic_checking
import include.plagiarism_checking
import include.comments_checking
import include.upload_google_sheet
import include.making_student_manual
import include.making_student_manual_group
import include.making_mid_final_exam_manual
import include.making_title_page
import include.merge_lab_manuals
import include.repository_template_operations
import include.global_vars
import include.set_initial_configuration
import web_automation.execute

############ MAIN MENU OF AUTOMATION SCRIPT  ##############

include.global_vars.init()
import re
def extract_number(name):
    match = re.search(r'\d+', name)
    return int(match.group()) if match else float('inf')

def select_options(selected_semester, selected_course_code):
    base_folder = selected_course_code.upper()
    subfolders = ["Assignments", "Labs"]
    selected_directory = ""
    selected_subdirectory = ""

    # Load the JSON data from the file
    with open('config.json', 'r') as file:
        config = json.load(file)

    # Access the 'semesters' dictionary
    semesters = config.get('semesters', {})

    print(f"Selected Course: {base_folder}\n")

    original_cwd = os.getcwd()

    directory_path = f"{original_cwd}/semesters/{include.global_vars.semester}{include.global_vars.year}/{selected_course_code.upper()}"
    os.chdir(directory_path)

    included_folders = ["Labs", "Assignments"]
    directories = [d for d in os.listdir() if os.path.isdir(os.path.join(directory_path, d))]
    filtered_directories = [d for d in directories if d in included_folders]

    # Optional: control display order
    preferred_order = ["Assignments", "Labs"]
    filtered_directories = [d for d in preferred_order if d in filtered_directories]

    # Display filtered directories with index starting from 1
    print("Directories are:")
    for index, directory in enumerate(filtered_directories, start=1):
        print(f"{index}: {directory}")

    # Get user input for directory
    selected_index = int(input("Select a directory by entering its index: "))
    if 1 <= selected_index <= len(filtered_directories):
        selected_directory = filtered_directories[selected_index - 1]
        print(f"Selected Directory: {selected_directory}")

        # Change to selected directory
        selected_path = os.path.join(directory_path, selected_directory)
        os.chdir(selected_path)

        # List subdirectories and sort them naturally
        subdirectories = sorted(
            [d for d in os.listdir() if os.path.isdir(d)],
            key=extract_number
        )

        if subdirectories:
            print(f"\nSubdirectories in '{selected_directory}':")
            for i, subdir in enumerate(subdirectories, start=1):
                print(f"{i}: {subdir}")

            sub_selected_index = int(input("Select a subdirectory by entering its index: "))
            if 1 <= sub_selected_index <= len(subdirectories):
                selected_subdirectory = subdirectories[sub_selected_index - 1]
                print(f"Selected Subdirectory: {selected_subdirectory}")
            else:
                print("Invalid subdirectory selection.")
        else:
            print(f"No subdirectories found in '{selected_directory}'.")
    else:
        print("Invalid selection.")

    # Go back to original directory
    os.chdir(original_cwd)
    include.global_vars.evaluation_name = selected_subdirectory

    # Assessment type selection
    github_assignment_type = ["individual", "group", "exam"]
    for index, gat in enumerate(github_assignment_type, start=1):
        print(f"{index}: {gat}")
    selected_assignment_type = input("Select Assessment Type: ")

    if selected_assignment_type == "1":
        include.global_vars.github_assignment_type = "individual"
    elif selected_assignment_type == "2":
        include.global_vars.github_assignment_type = "group"
    elif selected_assignment_type == "3":
        include.global_vars.github_assignment_type = "exam"
    else:
        print("Invalid choice. Please enter correct one.")

    # Final setup of global variables
    try:
        with open('config.json', 'r') as file:
            config = json.load(file)

        semesters = config.get('semesters', {})
        if selected_subdirectory and selected_subdirectory[0] == "A":
            include.global_vars.google_sheet_script_url = semesters[selected_semester][selected_course_code]["google_sheet_url_theory"]
        elif selected_subdirectory and selected_subdirectory[0] == "L":
            include.global_vars.google_sheet_script_url = semesters[selected_semester][selected_course_code]["google_sheet_url_lab"]

        include.global_vars.course_code = selected_course_code.upper()
        include.global_vars.evaluation_path = f"semesters/{selected_semester}/{selected_course_code.upper()}/{selected_directory}/{selected_subdirectory}"
        include.global_vars.google_sheet_tab = include.global_vars.evaluation_name

        classroom_name = semesters[selected_semester][selected_course_code.lower()]["name"]
        include.global_vars.google_sheet_name = f"{selected_semester}_{selected_course_code.upper()}_{selected_directory}"
        include.global_vars.github_repo_prefix = f"{classroom_name}-{include.global_vars.evaluation_name.lower()}".lower()

        print("Global variables updated successfully!")
    except Exception as e:
        print(f"Error: {e}")

    
def assignment_creation():
    option = 'y'

    while option.lower() in ['y', 'yes']:
        print("")
        print("**********Menu*************")
        print("1. Create Github Repository/Starter Code Template")
        print("11. Create Github Assignment (Web Automation)")
        print("2. Update Repository Template")
        print("3. Delete Repository Template")
        print("4. Download Repository Template")
        #print("5. Upload Repository URL to Google Sheet")
        #print("6. Create Google Classroom Assignment")
        #print("7. Create Github Assignment from Template Repo")
        #print("8. Delete Assignment from Github Classroom")
        print("0. Exit")
        print("**********Menu*************")
        print("")
        choice = input("Enter your choice (1-3, 0 to exit): ")

        if choice == '1':
            include.repository_template_operations.create_repository_template();
        elif choice == '11':
            web_automation.execute.cga_execute();
        elif choice == '2':
            include.repository_template_operations.update_repository_template();
        elif choice == '3':
            include.repository_template_operations.delete_repository_template();
        elif choice == '4':
            include.repository_template_operations.download_repository_template();
        #elif choice == '5':
            #print("incomplete")
        #elif choice == '6':
            #print("incomplete")
            #create_googleclassroom_assignment();    
        elif choice == '0':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 0.")

        option = input("Do you want to continue (Assignment Creation)? (y/n): ")

def documentation_creation(selected_semester, selected_course_code):
    option = 'y'
    while option.lower() in ['y', 'yes']:
        print("")
        print("**********Menu*************")
        print("1. Generate Complete Lab Manuals")
        print("0. Exit")
        print("**********Menu*************")
        print("")
        choice = input("Enter your choice (1-10): ")
        print("")
        if choice == '1':
            # x = input("Do you have generated title pages ?? ") 
            # if x == 'y' or 'yes':   
            include.making_title_page.make_title_page(selected_semester, selected_course_code);
            x = input("Press any key to continue complete manual generation: ")
            include.merge_lab_manuals.make_complete_labmanuals(selected_semester, selected_course_code);
        elif choice == '0':
            os.system('clear')
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter correct one.")

        option = 'y'



def actions_existing_evaluation_entire_class(selected_semester, selected_course_code):
    option = 'y'
    while option.lower() in ['y', 'yes']:
        print("")
        print("**********Menu*************")
        print("1. Evaluation")
        print("2. Plagiarism")
        print("3. Upload Result")
        print("4. Documentation")
        print("0. Exit")
        print("**********Menu*************")
        print("")          
        choice = input("Enter your choice (1-4): ")
        print("")            
        if choice == '1':
            option = 'y'
            while option.lower() in ['y', 'yes']:
                print("1. Run Test Cases")
                print("2. Comments Checking")
                print("0. Exit")
                choice = input("Select Category: ")
                print("") 
                if choice == '1':
                    include.automatic_checking.automatic_checking();
                elif choice == '2':
                    include.comments_checking.comments_checking_entire_class();
                elif choice == '0':
                    os.system('clear')
                    print("Exiting the program. Goodbye!")
                    break
                else:
                    print("Invalid choice")
                option = 'y'
        elif choice == '2':
            option = 'y'
            while option.lower() in ['y', 'yes']:
                print("1. Plagiarism Checking")
                print("2. Plagiarism Files Downloading")
                print("3. Plagiarism Match Checking")
                print("0. Exit")
                choice = input("Select Category: ")
                print("") 
                if choice == '1':
                    include.plagiarism_checking.plagiarism_checking();
                elif choice == '2':
                    include.plagiarism_checking.plagiarsim_files_downloading();
                elif choice == '3':
                    include.plagiarism_checking.plagiarism_match_checking ();
                elif choice == '0':
                    os.system('clear')
                    print("Exiting the program. Goodbye!")
                    break
                else:
                    print("Invalid choice")
                option = 'y'
        elif choice == '3':
                include.upload_google_sheet.upload_class_result(selected_semester, selected_course_code);
        elif choice == '4':
            option = 'y'
            while option.lower() in ['y', 'yes']:
                with open('config.json', 'r') as file:
                    json_data = file.read()
                data_dict = json.loads(json_data)
                assignment_type = include.global_vars.github_assignment_type
                print("1. Auto Generate Assessment Manuals")
                print("2. Mark Generated Assessment Manuals")
                print("3. Rename Lab Prefix")
                print("0. Exit")
                choice = input("Select Category: ")
                print("") 
                if choice == '1':
                    if assignment_type == "individual":
                        include.making_student_manual.make_Lab_Manuals();
                    elif assignment_type == "group":
                        include.making_student_manual_group.make_Lab_Manuals();
                    elif assignment_type == "exam":
                        include.making_mid_final_exam_manual.make_exam_manuals();
                elif choice == '2':
                    if assignment_type == "individual":
                        include.making_student_manual.mark_generated_Lab_Manuals();
                    elif assignment_type == "group":
                        include.making_student_manual_group.mark_generated_Lab_Manuals();
                    elif assignment_type == "exam":
                        include.making_mid_final_exam_manual.mark_generated_exam_manuals();
                elif choice == '3':
                    include.making_student_manual.rename_folders();
                   
                elif choice == '0':
                        os.system('clear')
                        print("Exiting the program. Goodbye!")
                        break
                else:
                    print("Invalid choice")
                option = 'y'
        elif choice == '0':
            os.system('clear')
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter correct one.")

        option = 'y'

def actions_existing_evaluation_single_student(selected_semester, selected_course_code, github_user):
    option = 'y'
    while option.lower() in ['y', 'yes']:
        print("")
        print("**********Menu*************")
        print("1. Evaluation")
        print("2. Upload Result")
        # print("4. Documentation")
        print("0. Exit")
        print("**********Menu*************")
        print("")          
        choice = input("Enter your choice (1-4): ")
        print("")            
        if choice == '1':
            option = 'y'
            while option.lower() in ['y', 'yes']:
                print("1. Run Test Cases")
                print("2. Comments Checking")
                print("0. Exit")
                choice = input("Select Category: ")
                print("") 
                if choice == '1':
                    include.automatic_checking.evaluate_single_student(github_user);
                elif choice == '2':
                    include.comments_checking.comments_checking_single_student(github_user);
                elif choice == '0':
                    os.system('clear')
                    print("Exiting the program. Goodbye!")
                    break
                else:
                    print("Invalid choice")
                option = 'y'
        elif choice == '2':
                include.upload_google_sheet.upload_single_result (selected_semester, selected_course_code);
        elif choice == '0':
            os.system('clear')
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter correct one.")

        option = 'y'


## Menu Driven Program ##
def assignment_operations():
    option = 'y'

    while option.lower() in ['y', 'yes']:
        print("")
        print("**********Menu*************")
        print("1. Create Github Assignment/Lab")
        print("2. Evaluate Assignment")
        print("0. Exit")
        print("**********Menu*************")
        print("")
        choice = input("Enter your choice (1-2, 0 to exit): ")
        os.system('clear') # clear screen
        if choice == '1':
            assignment_creation();
        elif choice == '2':
            assignment_evaluation();
        elif choice == '0':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 0.")

        option = "y"
import re
def natural_sort_key(s):
    """Helper function to sort strings containing numbers in natural order."""
    return [int(text) if text.isdigit() else text.lower() for text in re.split('(\d+)', s)]

def print_in_two_columns(items):
    # Sort the items to ensure they are in sequence naturally (Lab1, Lab2, ..., Lab10)
    items.sort(key=natural_sort_key)
    # Calculate the maximum length of item names for formatting
    max_length = max(len(item) for item in items)
    # Format the items into two columns
    for i in range(0, len(items), 2):
        if i + 1 < len(items):
            print(f"{i}: {items[i]:<{max_length + 4}} {i+1}: {items[i+1]}")
        else:
            print(f"{i}: {items[i]}")


def run_menu(selected_semester, selected_course_code):
    option = 'y'
    while option.lower() in ['y', 'yes']:
        os.system('clear')
        print(f"Selected Course: {selected_course_code.upper()}")
        print("")
        print("**********Menu*************")
        print("1. Create Github Assessment")
        print("2. Clone New Evaluation")
        print("3. Actions on Existing Evaluation")
        print("4. Documentation Creation")
        print("0. Exit")
        print("**********Menu*************")
        print("")
        choice = input("Enter your choice (1-4, 0 to exit): ")
        os.system('clear') # clear screen
        if choice == '1':
            include.local_structure_creation.local_structure_creation(selected_semester, selected_course_code);
            print("")
            assignment_creation();
        elif choice == '2':
            include.local_structure_creation.local_structure_creation(selected_semester, selected_course_code);
            #os.system('clear') # clear screen
            print("")
            print("1. Download Github Assignment (Individual/Group)")
            include.download_git_repositories.download_repositories();            
        elif choice == '3':
            option = 'y'
            while option.lower() in ['y', 'yes']:
                print("")
                print("**********Menu*************")
                print("1. Evaluate all submissions of the entire class")
                print("2. Evaluate a submission of a single student")
                print("0. Exit")
                print("**********Menu*************")
                print("")
                choice = input("Enter your choice (1-4, 0 to exit): ")
                if choice == '1':
                    select_options(selected_semester, selected_course_code)
                    actions_existing_evaluation_entire_class(selected_semester,selected_course_code)
                elif choice == '2':
                    github_user = input("Enter GitHub username (e.g., 23001musferah): ").strip()
                    select_options(selected_semester, selected_course_code)
                    actions_existing_evaluation_single_student(selected_semester,selected_course_code, github_user)
                elif choice == '0':
                    print("Exiting!")
                    break
                option = "y"
        elif choice == '4':
            documentation_creation(selected_semester, selected_course_code)
        elif choice == '0':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter correct one.")

        option = "y"
import re
def print_semester_status_and_select():
    """Retrieve and print lists of completed and incomplete semesters with course codes, then prompt user to select one."""
    selected_semester = ""
    # Load the configuration from the JSON file
    with open('config.json', 'r') as file:
        config = json.load(file)
        
    # Access the 'semesters' dictionary
    semesters = config.get('semesters', {})
    
    # Separate semesters into completed and incomplete
    completed_semesters = []
    incomplete_semesters = []
    
    for semester, details in semesters.items():
        status = details.get('status', 'unknown')
        if status == 'completed':
            completed_semesters.append((semester, details))
        elif status == 'incomplete':
            incomplete_semesters.append((semester, details))
    
    # Print the results
    print("Completed Semesters:")
    for index, (semester, details) in enumerate(completed_semesters, start=1):
        course_codes = ', '.join(code for code in details if code != 'status')
        print(f"{index}. {semester} (Courses: {course_codes})")
    
    print("\nIncomplete Semesters:")
    for index, (semester, details) in enumerate(incomplete_semesters, start=1):
        course_codes = ', '.join(code for code in details if code != 'status')
        print(f"{index}. {semester} (Courses: {course_codes})")

    # Prompt the user to select a semester
    try:
        semester_choice = int(input("\nSelect incomplete semester by number: "))
        if semester_choice <= 0 or semester_choice > len(incomplete_semesters):
            print("Invalid choice. Please select a valid number.")
            return
        
        # Determine the selected semester and its details
        selected_semester, selected_details = incomplete_semesters[semester_choice - 1]
        
        course_codes = []
        course_ids = []
        classroom_names = []
        classroom_urls = []
        google_sheet_lab_urls = []
        google_sheet_theory_urls = []
        # Print details of the selected semester
        print(f"\nSelected Semester: {selected_semester}")
        for course_code, course_details in selected_details.items():
            if course_code != 'status':  # Skip the status field
                #print(f"Course Code: {course_code}")
                course_codes.append(course_code)
                course_ids.append(course_details['id'])
                classroom_names.append(course_details['name'])
                classroom_urls.append(course_details['url'])
                classroom_urls.append(course_details['url'])
                google_sheet_theory_urls.append(course_details['google_sheet_url_theory'])
                google_sheet_lab_urls.append(course_details['google_sheet_url_lab'])

        
        if selected_semester.startswith("Spring"):
            semester = selected_semester[:6]  # Extract first 6 characters for the semester
            year = selected_semester[6:]      # Extract remaining characters for the year
            
            if year.isdigit() and len(year) == 4:  # Validate that the year is a 4-digit number
                include.global_vars.semester = semester
                include.global_vars.year = year
            else:
                print(f"Error: Year '{year}' is not a valid 4-digit number.")
        elif selected_semester.startswith("Fall"):
            semester = selected_semester[:4]  # Extract first 6 characters for the semester
            year = selected_semester[4:]      # Extract remaining characters for the year
            if year.isdigit() and len(year) == 4:  # Validate that the year is a 4-digit number
                include.global_vars.semester = semester
                include.global_vars.year = year
            else:
                print(f"Error: Year '{year}' is not a valid 4-digit number.")
        elif selected_semester.startswith("Summer"):
            semester = selected_semester[:6]  # Extract first 6 characters for the semester
            year = selected_semester[6:]      # Extract remaining characters for the year
            if year.isdigit() and len(year) == 4:  # Validate that the year is a 4-digit number
                include.global_vars.semester = semester
                include.global_vars.year = year
            else:
                print(f"Error: Year '{year}' is not a valid 4-digit number.")
        else:
            print(f"Error: The input '{selected_semester}' does not start with 'Spring', 'Summer' or 'Fall'.")
    
        # Prompt the user to select a course
        courses = {code: details for code, details in selected_details.items() if code != 'status'}
        print("Select a course:")
        for index, code in enumerate(courses, start=1):
            print(f"{index}. {code} - {courses[code]['name']}")
        
        course_choice = int(input("\nSelect a course by number: "))
        print(course_choice)
        if course_choice <= 0 or course_choice > len(courses):
            print("Invalid choice. Please select a valid number.")
            return
        # Determine the selected course and its details
        selected_course_code = list(courses.keys())[course_choice - 1]
        selected_course_details = courses[selected_course_code]
        
        # Print details of the selected course
        print(f"\nSelected Course: {selected_course_code}")
        print()
        print(f"Name: {selected_course_details['name']}")
        print(f"URL: {selected_course_details['url']}")
        print(f"Google Sheet URL (Theory): {selected_course_details['google_sheet_url_theory']}")
        print(f"Google Sheet URL (Lab): {selected_course_details['google_sheet_url_lab']}")

        include.global_vars.evaluation_path = "semesters/"+selected_semester+"/"+selected_course_code.upper()
        include.global_vars.course_code = selected_course_code.upper()
        include.global_vars.subject = selected_course_details['subject'] 
        include.global_vars.github_organization = selected_course_details['github_organization']
        run_menu(selected_semester, selected_course_code)
    except ValueError:
        print("Invalid input. Please enter a number.")


def create_semester():
    with open('config.json', 'r') as file:
            json_data = file.read()
    config = json.loads(json_data)
    # Create the main 'semesters' folder if it doesn't exist
    semesters_folder = "semesters"
    os.makedirs(semesters_folder, exist_ok=True)
    
    # Iterate through each semester in the config
    for semester_name, semester_data in config['semesters'].items():
        # Create the semester folder (e.g., Spring2024, Fall2024)
        semester_folder_path = os.path.join(semesters_folder, semester_name)
        os.makedirs(semester_folder_path, exist_ok=True)

        # Iterate through each course in the semester and create a folder for each
        for course_code in semester_data:
            if course_code != "status":  # Skip the 'status' key
                course_folder_path = os.path.join(semester_folder_path, course_code.upper())
                os.makedirs(course_folder_path, exist_ok=True)
    
    print("All folders created successfully.")


def execute_script():
    option = 'y'
    while option.lower() in ['y', 'yes']:
        #os.system('clear')
        print("")
        print("**********Menu*************")
        print("0. Configure Semester (New Users Only)")
        print("1. Execute")
        print("00. Exit")
        print("**********Menu*************")
        print("")
        choice = input("Enter your choice (0-1, 00 to exit): ")
        os.system('clear') # clear screen
        if choice == '0':
            include.set_initial_configuration.set_initial_configuration();
        elif choice == '1':
            print_semester_status_and_select()
        elif choice == '00':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter correct one.")

        option = "y"

create_semester()
execute_script()