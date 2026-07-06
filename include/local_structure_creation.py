import os
import include.global_vars
import include.update_config
import json

def local_structure_creation (selected_semester, selected_course_code):
    evaluation_name = ""
    github_repo_prefix = ""
    github_rep_name = ""
    selected_prefix_format =""
    google_sheet_name = ""
    subfolders = ["Assignments", "Labs"]
    # Load the JSON data from the file
    with open('config.json', 'r') as file:
        config = json.load(file)    
    # Access the 'semesters' dictionary
    semesters = config.get('semesters', {})
    classroom_name = semesters[selected_semester][selected_course_code.lower()]["name"]
    print(f"Selected Course: {selected_course_code.upper()}")
    for index, subfolder in enumerate(subfolders):
        print(f"{index}: {subfolder}")
    subfolders = ["Assignments", "Labs", "Lab_Manual"]

    selected_subfolder = input("Select Category: ")
    
    if selected_subfolder == "0":
        print(f"Selected_Evaluation: Assignments")
        print("")
        prefix_formates = ["Conventional Prefix Format", "Input Prefix"]
        for index, format in enumerate(prefix_formates):
            print(f"{index+1}: {format}")
        selected_prefix_format = input("Select Prefix Format: ")
        if selected_prefix_format == "1":
            for i in range(1, 16):
                print(f"{classroom_name}-Assignment{i}")
            evaluation_number = int(input("Select Prefix (1-15): "))
            evaluation_name = f"Assignment{evaluation_number}"
            github_repo_prefix = classroom_name+"-"+evaluation_name
        elif selected_prefix_format == "2":
            github_repo_prefix = input("Enter Prefix: ")
            evaluation_number = input("Enter Evaluation Number (1-15): ")
            evaluation_name = f"Assignment{evaluation_number}"

        else:
            print("Invalid category selection.")
    elif selected_subfolder == "1":
        print(f"Selected_Evaluation: Labs")
        print("")
        prefix_formates = ["Conventional Prefix Format", "Input Prefix"]
        for index, format in enumerate(prefix_formates):
            print(f"{index+1}: {format}")
        selected_prefix_format = input("Select Prefix Format: ")
        if selected_prefix_format == "1":
            for i in range(1, 16):
                print(f"{classroom_name}-Lab{i}")
            evaluation_number = int(input("Select Prefix (1-15): "))
            evaluation_name = f"Lab{evaluation_number}"
            github_repo_prefix = classroom_name+"-"+evaluation_name
        elif selected_prefix_format == "2":
            github_repo_prefix = input("Enter Prefix: ")
            evaluation_number = input("Enter Evaluation Number (1-15): ")
            evaluation_name = f"Lab{evaluation_number}"

        else:
            print("Invalid category selection.")
    else:
        print("Invalid category selection.")
    include.global_vars.evaluation_name = evaluation_name
    include.global_vars.github_repo_prefix = github_repo_prefix.lower()
    include.global_vars.github_rep_name = f"{classroom_name}-Template-{evaluation_name}"
    include.global_vars.google_sheet_name = selected_semester+"_"+selected_course_code.upper()+"_"+subfolders[int(selected_subfolder)]
    include.global_vars.google_sheet_tab = evaluation_name
    evaluation_path = os.path.join(os.path.join(selected_course_code, subfolders[int(selected_subfolder) ]), evaluation_name)
    include.global_vars.evaluation_path = f"semesters/{selected_semester}/{evaluation_path}"
    include.update_config.update_config_json_file(selected_semester, selected_course_code,evaluation_name,include.global_vars.evaluation_path, github_repo_prefix, selected_prefix_format)
    
    #include.global_vars.init()
