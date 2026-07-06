
import subprocess
import os
import include.global_vars
import json
import requests
import shutil

########## Function to Download Repositories using Github Classroom Cli ##########

def download_git_repositories_gh():
    evaluation_path = include.global_vars.evaluation_path
    # Command 1: Log in using the token
    command1 = f'gh auth login --with-token < {include.global_vars.token_file}'
    print(f"Downloading repositories with id {include.global_vars.github_repo_id}")
    command2 = f'gh classroom clone starter-repo -a {include.global_vars.github_repo_id} --directory {evaluation_path}'
    command3 = f'gh classroom clone student-repos -a {include.global_vars.github_repo_id} --directory {evaluation_path}'
    # Move files and clean up for each page
    #command4 = f'mv "{evaluation_path}/{include.global_vars.github_repo_prefix}-submissions/"/* "{evaluation_path}"'
    #command5 = f'rm -r "{evaluation_path}/{include.global_vars.github_repo_prefix}-submissions/"'
    # Execute the commands for each page
    subprocess.run(command1, shell=True, check=True)
    try:    
        subprocess.run(command2, shell=True, check=True)
    except Exception as e:
        print("Template repository NOT downloaded successfully")
    try:
        subprocess.run(command3, shell=True, check=True)
    except Exception as e:
        print("All repositories NOT downloaded successfully")
        os.system('clear')
    '''
    try:
        subprocess.run(command4, shell=True, check=True)
        subprocess.run(command5, shell=True, check=True)
        print("All repositories moved successfully")
    except subprocess.CalledProcessError as e:
        print("All repositories NOT moved successfully")
    '''
    # Full path of the source directory
    source_dir = os.path.join(evaluation_path, f"{include.global_vars.github_repo_prefix}-submissions")

    # Move files from source_dir to evaluation_path
    for file_name in os.listdir(source_dir):
        source_file = os.path.join(source_dir, file_name)
        destination_file = os.path.join(evaluation_path, file_name)
        try:
            shutil.move(source_file, destination_file)
            print(f"Moved {source_file} to {destination_file}")
        except Exception as e:
            print(f"Error moving {source_file} to {destination_file}: {e}")

    # Remove the source directory after moving files
    try:
        shutil.rmtree(source_dir)
        print(f"Removed directory {source_dir}")
    except Exception as e:
        print(f"Error removing directory {source_dir}: {e}")
    
    print("All Repositories Downloaded and Moved Successfully")


def download_single_student_repo_gh():
    evaluation_path = include.global_vars.evaluation_path

    github_username = input("Enter the GitHub username of the student (e.g., 23001musferah): ").strip()
    if not github_username:
        print("No username entered.")
        return

    # Construct the repo URL
    repo_url = f"https://github.com/{include.global_vars.github_organization}/{include.global_vars.github_repo_prefix}-{github_username}.git"

    # Construct target directory name
    folder_name = f"{include.global_vars.github_repo_prefix}-{github_username}"
    target_dir = os.path.join(evaluation_path, folder_name)

    # If the folder already exists, delete it
    if os.path.exists(target_dir):
        print(f"Directory {target_dir} already exists. Overwriting...")
        shutil.rmtree(target_dir)

    try:
        # Clone the repo
        subprocess.run(["git", "clone", repo_url, target_dir], check=True)
        print(f"Cloned repository for {github_username} into {target_dir}")
    except subprocess.CalledProcessError as e:
        print(f"Failed to clone repository for {github_username}: {e}")



########## Function to Download Repositories using Python HTTP Request ##########

def get_students_list(page_number):
    try:
        output = subprocess.check_output(["gh", "classroom", "accepted-assignments", "-a", include.global_vars.github_repo_id, "--page", str(page_number)], text=True)
        #print(output)
        # Split the output into lines
        lines = output.strip().split('\n')

        # Initialize an empty list to store student information
        students_info = []

        # Iterate over each line starting from the second line (skipping the header)
        for line in lines[4:]:
            # Split the line by tab (\t) to separate columns
            columns = line.split()

            # Extract relevant information from each column
            student_id = columns[4]  # Assuming student ID is at index 0
            #print(student_id)
            # Append student information as a tuple to the students_info list
            students_info.append(student_id)

        # Define the file path to store the list of students
        file_path = include.global_vars.evaluation_path + "/students_list.txt"
        #print(file_path)
        # Write the list of students to the file
        with open(file_path, "a") as file:
            # Write each student's information
            for student_info in students_info:
                file.write(student_info + "\n")
    except Exception as e:
        print(f"Page number is {page_number}")

# Function to download GitHub repositories
def download_git_repositories_http():
    # Path to the bash script
    # Get students list
    for i in range(1, 4):
        get_students_list(i)
    # Print a message to indicate the file creation
    print(f"Student list has been stored in {include.global_vars.evaluation_path}")
    bash_script_path = "include/clone.sh"
    # Run the bash script using subprocess
    try:
        subprocess.run(["bash", bash_script_path,include.global_vars.github_username, include.global_vars.github_ssh_key, include.global_vars.github_organization, include.global_vars.github_repo_prefix,include.global_vars.evaluation_path,include.global_vars.github_rep_name], check=True)
        try:
            original_path = include.global_vars.evaluation_path+"/"+include.global_vars.github_rep_name
            os.rename(original_path, os.path.join(os.path.dirname(original_path), include.global_vars.github_repo_prefix.lower()))
            print("File has been renamed successfully")
        except Exception as e:
            print("Fill NOT renamed successfully")
        print("Bash script executed successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")

def download_repositories():
    option = 'y'
    while option.lower() in ['y', 'yes']:
        print("Download Options:")
        print("1. Download with GitHub Repos of all students")
        print("2. Download with GitHub Repos of single students")
        print("3. Download with CURL")
        print("0. Exit")
        option = input("Input: ")
        print("")
        if option == '1':    
            download_git_repositories_gh()
        elif option == '2':
            download_single_student_repo_gh()
        elif option == '3':
            download_git_repositories_http()
        elif option == '0':
            break
        else :
            print("Invalid Input")
        option = "y"