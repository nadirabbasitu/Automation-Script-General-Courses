import json

def init():
    global evaluation_name 
    global github_username
    global github_ssh_key 
    global github_repo_prefix 
    global github_rep_name 
    global github_organization 
    global github_classroom_url 
    global github_classroom_code
    global github_classroom_id 
    global course_code 
    global semester
    global subject
    global year

    global google_sheet_name 
    global google_sheet_tab 
    global google_sheet_script_url 
    global plagiarism_cut 
    global functionality_scaled_marks
    global plagiarism_moss_userid 
    global evaluation_path 
    global token_file 
    global github_repo_id 
    global github_assignment_type
    global github_assignment_deadline



    with open("config.json", 'r') as file:
        # Read JSON data
        data = json.load(file)

    # Initialize variables
    github_username = data['github_username']
    github_ssh_key = data['github_ssh_key']
    plagiarism_cut = data['plagiarism_cut']
    functionality_scaled_marks = data['functionality_scaled_marks']
    plagiarism_moss_userid = data['plagiarism_moss_userid']
    token_file = data['token_file']

    semester = ""
    evaluation_name = ""
    github_repo_prefix = ""  # change this
    github_rep_name = ""  # change this
    github_classroom_code = ""
    github_classroom_id = ""
    github_classroom_name = ""
    github_classroom_url =""
    course_code = ""
    subject = ""
    year = ""
    github_organization = ""
    google_sheet_name = ""  # change this
    google_sheet_tab = ""  # should be equal to evaluation name
    google_sheet_script_url = ""
    evaluation_path = ""  # determined on runtime
    github_repo_id = ""  # change this
    github_assignment_type = ""
    github_assignment_deadline = ""


