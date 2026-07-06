import json
import os

def set_initial_configuration():
    """
    Function to add a new semester, courses, and directories to the configuration JSON file.
    """
    # Load the existing configuration
    try:
        with open("config.json", "r") as file:
            json_content = json.load(file)
    except FileNotFoundError:
        print("Error: config.json file not found. Please ensure the file exists in the current directory.")
        return
    except json.JSONDecodeError:
        print("Error: config.json file is not in a valid JSON format.")
        return

    # Prompt user for new semester details
    semester_name = input("Enter the semester name (e.g., Spring2025): ").strip()
    if not semester_name:
        print("Semester name cannot be empty. Please try again.")
        return

    courses = {}
    for i in range(2):  # Loop to gather details for two courses
        print(f"\n--- Enter details for Course {i + 1} ---")
        course_code = input("Enter the course code (e.g., ce101): ").strip().lower()
        course_id = input(f"Enter the {course_code.upper()} GitHub Classroom ID (e.g., 202773): ").strip()
        github_org = input(f"Enter the {course_code.upper()} GitHub Organization: ").strip()
        subject = input(f"Enter the {course_code.upper()} Subject (e.g., OOP): ").strip()
        classroom_name = input(f"Enter the {course_code.upper()} Classroom Name (e.g., {semester_name}-{course_code.upper()}-OOP): ").strip()
        classroom_url = input(f"Enter the {course_code.upper()} Classroom URL: ").strip()
        theory_url = input(f"Enter the Google Sheet URL for {course_code.upper()} Theory: ").strip()
        lab_url = input(f"Enter the Google Sheet URL for {course_code.upper()} Lab: ").strip()

        # Add course details to the courses dictionary
        courses[course_code] = {
            "id": course_id,
            "github_organization": github_org,
            "subject": subject,
            "name": classroom_name,
            "url": classroom_url,
            "google_sheet_url_theory": theory_url,
            "google_sheet_url_lab": lab_url
        }

    semester_status = input("\nEnter the semester status (e.g., incomplete): ").strip()

    # Construct the new semester entry
    new_semester = courses
    new_semester["status"] = semester_status

    # Update the JSON content
    json_content["semesters"][semester_name] = new_semester

    # Save the updated JSON content back to the file
    try:
        with open("config.json", "w") as file:
            json.dump(json_content, file, indent=4)
        print(f"\nNew semester '{semester_name}' added successfully!")
    except Exception as e:
        print(f"Error saving to config.json: {e}")
        return