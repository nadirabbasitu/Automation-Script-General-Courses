# importing libraries
import os
import base64
import re
import requests
# importing global variables
import include.global_vars
from git import Repo
base_folder_path = "github_template/"

def create_repository_template():
    print(" ")
    os.system('clear')
    print("Creating Template for Assignment/Lab ...")
    print(" ")
    # GitHub Personal Access Token
    # File paths to upload
    folder_path = "github_template/"
    # File paths to upload
    # Base URL for GitHub API
    BASE_URL = "https://api.github.com"

    # Authentication headers
    headers = {
        "Authorization": f"token {include.global_vars.github_ssh_key}",
        "Accept": "application/vnd.github.v3+json"
    }

    repo_url = " https://github.com/"+ include.global_vars.github_organization+"/"+ include.global_vars.github_rep_name# Initialize repo_url variable

    # Check if the repository already exists
    check_repo_url = f"{BASE_URL}/repos/{include.global_vars.github_organization}/{include.global_vars.github_rep_name}"
    response = requests.get(check_repo_url, headers=headers)

    if response.status_code == 200:
        print("Repository already exists. Skipping creation.")
    else:
        # Create repository
        repo_data = {
            "name": include.global_vars.github_rep_name,
            "auto_init": True,  # This will initialize the repository with a README file
            "private": True,     # Make the repository private
            "is_template": True
        }

        try:
            repo_creation_url = f"{BASE_URL}/orgs/{include.global_vars.github_organization}/repos"
            response = requests.post(repo_creation_url, json=repo_data, headers=headers)
            response.raise_for_status()  # Raise an exception for non-2xx status codes

            # Check if the repository creation was successful
            if response.status_code == 201:
                repo_url = response.json()["html_url"]
                print(f"Repository created successfully: {repo_url}")

                # Mark the repository as a template
                template_url = f"{BASE_URL}/repos/{include.global_vars.github_organization}/{include.global_vars.github_rep_name}"
                template_data = {
                    "private": True  # Mark the repository as private template
                }
                response = requests.post(template_url, json=template_data, headers=headers)
                response.raise_for_status()  # Raise an exception for non-2xx status codes
                print("Repository marked as a private template.")
                #print(os.getcwd())
                ## Upload files and folders to the repository
                upload_file_or_folder(folder_path)

        except requests.exceptions.RequestException as e:
            print("Error:", e)
    # Print the repository URL if it was created
    if repo_url:
        print(f"Repository URL: {repo_url}")

    #Create assignment on github classroom
    
    ASSIGNMENT_TITLE = re.sub(r'-Template', '', include.global_vars.github_rep_name)
    print("Assignment URL: "+ ASSIGNMENT_TITLE)

def upload_file_or_folder(path):
    # Check if the path is a file
    if os.path.isfile(path):
        upload_file(path)
    # Check if the path is a directory
    elif os.path.isdir(path):
        for root, dirs, files in os.walk(path):
            for file in files:
                file_path = os.path.join(root, file)
                upload_file(file_path)


def upload_file(file_path):
    
     # Authentication headers
    headers = {
        "Authorization": f"token {include.global_vars.github_ssh_key}",
        "Accept": "application/vnd.github.v3+json"
    }

    # Define the file name
    relative_path = os.path.relpath(file_path, "github_template/")
    file_url = f"https://api.github.com/repos/{include.global_vars.github_organization}/{include.global_vars.github_rep_name}/contents/{relative_path}"

    # Read the file content
    with open(file_path, "rb") as file:
        file_content = file.read()

    # Encode file content as base64
    file_content_base64 = base64.b64encode(file_content).decode('utf-8')

    # Create the file content data
    file_data = {
        "message": f"Add {relative_path}",
        "content": file_content_base64,  # Include base64-encoded content in the payload
        "encoding": "base64"             # Specify encoding as base64 for binary content
    }

    # Send a PUT request to create/update the file
    response = requests.put(file_url, json=file_data, headers=headers)

    # Check if the file upload/update was successful
    if response.status_code == 201 or response.status_code == 200:
        print(f"File '{relative_path}' uploaded successfully.")
    else:
        print(f"Failed to upload file '{relative_path}': {response.json()}")

def delete_repository_template():
    print("")
    os.system('clear')
    print("Deleting Template Assignment/Lab ...")
    print("")
    
    # Base URL for GitHub Classroom API
    BASE_URL = "https://api.github.com"

    # Authentication headers
    headers = {
        "Authorization": f"token {include.global_vars.github_ssh_key}",
        "Accept": "application/vnd.github.v3+json"
    }

    # Construct the URL of the repository endpoint
    repo_url = f"{BASE_URL}/repos/{include.global_vars.github_organization}/{include.global_vars.github_rep_name}"

    # Construct the request body
    delete_data = {
        "is_template": True,
        "private": True
    }

    # Send a DELETE request to delete the repository as a template repository
    response = requests.delete(repo_url, headers=headers, json=delete_data)
    os.system('clear')
    # Check if the request was successful
    if response.status_code == 204:
        print(f"Repository {repo_url} deleted successfully.")
    else:
        print(f"Failed to delete repository. Status code: {response.status_code}")
    
    os.system('clear')

def download_repository_template():
    os.system('clear')
    print("Downloading Repository Template ...")
    
    # GitHub organization or user name
    github_organization = include.global_vars.github_organization
    
    # GitHub repository name
    github_rep_name = include.global_vars.github_rep_name
    
    # Path where you want to clone the repository
    clone_path = os.path.join(os.getcwd(), github_rep_name)  # Use os.getcwd() to get the current working directory
    
    # Authentication using SSH key
    os.environ["GIT_SSH_COMMAND"] = f"ssh -i {include.global_vars.github_ssh_key}"
    
    # Construct the SSH URL of the repository
    repo_url = f"git@github.com:{github_organization}/{github_rep_name}.git"

    # Clone the repository
    try:
        Repo.clone_from(repo_url, clone_path)
        print(f"Repository template cloned successfully.")
        
        # Rename the downloaded repository folder
        os.rename(clone_path, os.path.join(os.getcwd(), github_rep_name))
        print(f"Repository template renamed to '{github_rep_name}'.")
        
    except Exception as e:
        print(f"Failed to clone repository: {str(e)}")


def update_repository_template():
    os.system('clear')
    print("Updating Repository Template")
    delete_repository_template()
    print("Creating Repository Template")
    create_repository_template()