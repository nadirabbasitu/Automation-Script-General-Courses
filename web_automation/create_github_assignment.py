import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import json
import os
def run():
    print(os.getcwd())
    json_file_path=os.getcwd()
    json_file_path = json_file_path+r"\config.json"
    print(json_file_path)
    # Open the JSON file
    with open(json_file_path, 'r') as file:
        # Load the JSON data
        data = json.load(file)
    deadline=data.get("github_assignment_deadline")
    print(deadline)    
    course_code=data.get("evaluation_path")
    course_code=course_code[:5].lower()
    print(course_code)
    v=data.get("github_rep_name")
    template_name=data.get("github_rep_name")
    github_template = v.replace("Template-", "")
    print("Assignment Name: ", github_template)
    CHROME_USER_DIR = 'C:/Users/SHOP WITH HOPE/AppData/Local/Google/Chrome/User Data'
    # Initialize Chrome WebDriver with remote debugging enabled
    options = webdriver.ChromeOptions()
    options.add_argument(f"user-data-dir={CHROME_USER_DIR}")
    options.add_argument("profile-directory=Default")
    options.add_argument('--remote-debugging-port=9222')
    driver = webdriver.Chrome(options=options)

    # Now you can interact with the existing Chrome session
    assignment_url = f'https://classroom.github.com/classrooms/156919791-spring2024-{course_code}-oop/new_assignments/new'
    driver.get(assignment_url)
    wait = WebDriverWait(driver, 10)

    wait.until(EC.element_to_be_clickable((By.ID, "assignment_form_title"))).send_keys(github_template)

    deadline_input = wait.until(EC.element_to_be_clickable((By.ID, "assignment_form_deadline_deadline_at")))


    # Clear any existing value in the input field
    deadline_input.clear()

    #driver.execute_script(f"arguments[0].setAttribute('value', '2021-06-30T00:00:00Z')", deadline_input) 

    # Send the keys in the desired format ("MM/DD/YYYY hh:mm AM/PM")
    #deadline_input.send_keys(deadline)
    deadline_input.send_keys('02-25-002024T11:59p')


    wait.until(EC.element_to_be_clickable((By.ID, "assignment_form_deadline_remove_write_access"))).click()

    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit' and normalize-space() = 'Continue']"))).click()

    wait.until(EC.element_to_be_clickable((By.ID, "github-repo-input--default"))).send_keys(f'ITU-Lahore-OOP/{template_name}')

    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit' and normalize-space() = 'Continue']"))).click()

    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit' and normalize-space() = 'Create assignment']"))).click()

    # Find the clipboard copy element by its class name
    clipboard_element = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "js--clipboard-button")))

    # Get the value attribute from the clipboard copy element
    clipboard_value = clipboard_element.get_attribute("value")

    # Print the value
    print("Copied value:", clipboard_value)

    time.sleep(5)  # Wait for demonstration purposes

    # Close the Chrome WebDriver connection
    driver.quit()

run();