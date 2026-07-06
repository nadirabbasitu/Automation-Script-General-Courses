import requests
import json
from requests.auth import HTTPBasicAuth
import os
import re
# importing global variables
import include.global_vars

import json

# Define comments based on functionality and code comments marks
# def get_comments(marks, code_comments_marks):
#     functionality_comments = {
#         0: "Functionality not working.",
#         1: "Significant improvement needed.",
#         2: "Progress but more work required.",
#         3: "Average work and needs improvement.",
#         4: "Good job but can be polished further.",
#         5: "Excellent work and meets the requirements."
#     }

#     code_comments_comments = {
#         0: "No code comments provided.",
#         1: "Minimal comments, consider adding more details.",
#         2: "Basic comments, but more thorough explanations needed.",
#         3: "Good comments, but there's room for more clarity.",
#         4: "Well-commented code, with only minor improvements needed.",
#         5: "Well-commented code."
#     }
    
#     functionality_comment = functionality_comments.get(marks, "")
#     code_comments_comment = code_comments_comments.get(code_comments_marks, "")
    
#     return functionality_comment+" "+ code_comments_comment

# def script_comments():
#     # Load data from the JSON file
#     with open(f'{include.global_vars.evaluation_path}/results.json', 'r') as file:
#         data = json.load(file)


#     # Update each object in the data with the new key and comments
#     for entry in data:
#         entry['script_comments'] = get_comments(entry.get('functionality_marks', 0),entry.get('code_comments_marks', 0))

#     # Save the updated data back to the JSON file
#     with open(f'{include.global_vars.evaluation_path}/results.json', 'w') as file:
#         json.dump(data, file, indent=4)

#     #print("Updated data has been saved to results.json")

def upload_class_result(selected_semester, selected_course_code):
    #script_comments()
    os.system('clear')
    print("Uploading Result to Google Sheet ...")
    # Define the data
    with open(f'{include.global_vars.evaluation_path}/results.json', 'r') as file:
        data = json.load(file)

    # Define the parameters
    params = {
        "passKey": "TestKeyUBS",
        "submissionName": include.global_vars.google_sheet_tab
    }
    # Create the query string for the parameters
    query_string = "&".join([f"{key}={value}" for key, value in params.items()])

    # Full URL with the query parameters
    full_url = f"{include.global_vars.google_sheet_script_url}?{query_string}"

    # Headers, including basic authorization if needed
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Basic <Base64 of user:password>"
    }

    # Payload
    payload = json.dumps({"results": data})

    # Make the POST request
    response = requests.post(full_url, headers=headers, data=payload)

    # Print the response from the server
    print("Response Status Code:", response.status_code)
    print("Response Text:", response.text)
    print("Result Uploaded Successfully")
    print()

    # Parse the JSON response
    jsonData = response.json()

    # Check for success
    if not jsonData.get("success", True):
        print("Failed in API")
        print(params)

    return jsonData

def upload_single_result(selected_semester, selected_course_code):
    os.system('clear')
    print("Uploading Result to Google Sheet ...")
    # Define the data
    with open(f'{include.global_vars.evaluation_path}/single_result.json', 'r') as file:
        data = json.load(file)
    # Define the parameters
    params = {
        "passKey": "TestKeyUBS",
        "submissionName": include.global_vars.google_sheet_tab
    }

    # Build query string
    query_string = "&".join([f"{key}={value}" for key, value in params.items()])
    
    # Full URL (replace with your actual script URL if needed)
    full_url = f"{include.global_vars.google_sheet_script_url}?{query_string}"

    # Headers
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Basic <Base64 of user:password>"
    }

    # Payload with a **single-object array**
    payload = json.dumps({"results": [data]})

    # Make the POST request
    response = requests.post(full_url, headers=headers, data=payload)

    # Print result
    print("Response Status Code:", response.status_code)
    print("Response Text:", response.text)

    if not response.ok or not response.json().get("success", False):
        print("Upload failed")
    else:
        print("Single result uploaded successfully")



