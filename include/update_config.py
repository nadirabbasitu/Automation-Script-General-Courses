import json
import subprocess
import re
import datetime
import include.global_vars

def get_deadline():
    # Get the current year
    current_year = datetime.datetime.now().year
    #print(current_year)
    # Get today's date
    today = datetime.datetime.today()
    #print(today)
    # Calculate the difference in days between today and the next Sunday (6 for Saturday, 0 for Sunday)
    days_until_sunday = (6 - today.weekday()) % 7
    #print("dfdf",days_until_sunday)
    # Calculate the date of the next Sunday
    next_sunday = today + datetime.timedelta(days=days_until_sunday)
    #print("dfsd",next_sunday)
    # Extract month and day as numbers
    sunday_month = next_sunday.strftime("%m")
    sunday_day = next_sunday.strftime("%d")
    print("Current Year:", current_year)
    print("Next Sunday's month :", sunday_month)
    print("Next Sunday's day:", sunday_day)
    set_deadline = f'{sunday_month}-{sunday_day}-00{current_year}T11:59p'
    return set_deadline

def get_assignment_info_by_title(classroom_id, title_part):
    try:
        # Run the command and capture its output
        command = f"gh classroom assignments -c {classroom_id}"
        output = subprocess.check_output(command, shell=True, text=True)
        #print(output)
        # Split the output into lines and iterate over them
        lines = output.splitlines()[2:]  # Skip the first two lines
        for line in lines:
            columns = line.strip().split(maxsplit=5)
            assignment_id = columns[0]
            assignment_title = columns[1]
            assignment_type = columns[3]
            #print(assignment_id, " ", assignment_title, " ", assignment_type)
            if title_part.lower() in assignment_title.lower():
                return assignment_id, assignment_title, assignment_type

    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")

    return "None", "None", "None"

def get_assignment_info_by_complete_title(classroom_id, exact_title):
    try:
        # Run the command and capture its output
        command = f"gh classroom assignments -c {classroom_id}"
        output = subprocess.check_output(command, shell=True, text=True)
        
        # Split the output into lines and iterate over them
        lines = output.splitlines()[2:]  # Skip the first two lines
        for line in lines:
            columns = line.strip().split(maxsplit=5)
            assignment_id = columns[0]
            assignment_title = columns[1]
            assignment_type = columns[3]
            
            if exact_title == assignment_title:
                return assignment_id, assignment_title, assignment_type

    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")

    return "None", "None", "None"


def update_config_json_file(selected_semester,course_code,evaluation_name,evaluation_path, grp, selected_prefix_format):
    assignment_id = ""
    assignment_title = ""
    assignment_type = ""
    try:
        with open('config.json', 'r') as file:
            config = json.load(file)    
        # Access the 'semesters' dictionary
        semesters = config.get('semesters', {})
        classroom_id = semesters[selected_semester][course_code.lower()]["id"]
        classroom_name = semesters[selected_semester][course_code.lower()]["name"]
        classroom_url = semesters[selected_semester][course_code.lower()]["url"]
        github_organization = semesters[selected_semester][course_code.lower()]["github_organization"]
        try:
            if selected_prefix_format == "1":
                assignment_id, assignment_title, assignment_type = get_assignment_info_by_title(classroom_id, evaluation_name)
            elif selected_prefix_format == "2":
                assignment_id, assignment_title, assignment_type = get_assignment_info_by_complete_title(classroom_id, grp)
        except Exception as e:
            assignment_id="None"
            assignment_type="None"
            print("Assignment is NOT currently created")
        print("")
        print(f"Semester: {include.global_vars.semester} Year: {include.global_vars.year}")
        print(f'Github Organization: {include.global_vars.github_organization}' )
        print(f"Course Code: {course_code.upper()}")
        print(f"Classroom Id: {classroom_id}")
        #print(f"Classroom URL: {classroom_url}")
        print(f"Assignment Title: {assignment_title} ")
        print(f"Github Template: {include.global_vars.github_rep_name} ")
        print(f"Assignment Type: {assignment_type} ")
        print(f"Assignment Download Id: {assignment_id}")
        print("")
        
        deadline=get_deadline()
        
        include.global_vars.github_assignment_deadline = deadline
        include.global_vars.github_assignment_deadline = assignment_title
        include.global_vars.github_assignment_type = assignment_type
        include.global_vars.github_repo_id = assignment_id

        print("Global Variables updated successfully!")

    except Exception as e:
        print(f"Error: {e}")



