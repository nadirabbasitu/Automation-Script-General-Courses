import os
import subprocess
import json
import shutil
from unittest.mock import patch
import re
import include.global_vars

#*****************************Result Comparision******************************

def calculate_marks(answers, correct_answers):
    marks = 0
    for ans, correct_ans in zip(answers, correct_answers):
        if ans == correct_ans:
            marks += 1
    return marks
def result_checking ():
    try:
        data = read_cached_results()
        evaluation_path=include.global_vars.evaluation_path 
        github_repo_prefix=f"{include.global_vars.github_repo_prefix}-" 
        key_path = os.path.join(evaluation_path, 'answers.txt')
        if os.path.exists(key_path):
            with open(key_path, 'r') as ans_file:
                correct_answers = ans_file.readline().strip().split(',')
        #print(key_path)
        #print(os.listdir(path=evaluation_path))
        for folder_name in os.listdir(path=evaluation_path):
            if folder_name.startswith(github_repo_prefix):
                student_name = folder_name[len(github_repo_prefix):]  # Extract the student's name
                print(student_name)
                answers_path = os.path.join(evaluation_path,folder_name, 'answers.txt')
                if os.path.exists(answers_path):
                    with open(answers_path, 'r') as ans_file:
                        folder_answers = ans_file.readline().strip().split(',')
                    marks = calculate_marks(folder_answers, correct_answers)
                    total_marks = min(marks, 11)  # Ensure the maximum is 10
                    print(total_marks)
                    new_entry = {
                                        "githubUser": student_name,
                                        "functionality_marks": total_marks
                                }
                        
                    for entry in data:
                        if entry["githubUser"] == student_name:
                            entry.update(new_entry)
                            break
                    else:
                        # If the entry doesn't exist, append the new entry
                        data.append(new_entry)
        write_cached_results(data)
    except Exception as e:
        print(f"Error: Add anwers.txt in path {key_path}")

#*****************************JSON FILE ******************************
def read_cached_results ():
    evaluation_path=include.global_vars.evaluation_path 
    file_path = os.path.join(evaluation_path,'results.json')
    if os.path.exists(file_path):
        with open(os.path.join(evaluation_path,'results.json'), 'r') as json_file:
            data = json.load(json_file)
    else:
        data = []
    return data

def write_cached_results (data):
    evaluation_path=include.global_vars.evaluation_path 
    file_path = os.path.join(evaluation_path,'results.json')
    #print("papapapa",file_path)
    with open(file_path, 'w') as json_file:
       json.dump(data, json_file, indent=4)  # indent for pretty formatting
       
#*****************************Test Cases Section Started******************************
import sys
# Define a function to write prints to a file

def run_tests_for_folder(folder_path, tc_file, command):
    functionality_scaled_marks=include.global_vars.functionality_scaled_marks
    try:
        # Command to run "make test"
        command = f"{command}"

        # Set the timeout for the process (in seconds)
        timeout = 60  # Adjust the timeout value as needed

        # Run the command and capture the output with a timeout
        process = subprocess.run(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.PIPE, text=True, timeout=timeout)

        # Get the output and errors
        output = process.stdout
        errors = process.stderr

        # Check if the process returned an error code
        return_code = process.returncode
        if return_code != 0:
            print(f"Command returned an error with exit code {return_code}")
            print(f"Error output:\n{errors}")
            # Handle the error condition here, for example, return an error code or raise an exception.
            # You can also add specific error handling for known error codes.
            
        # Print the output and errors (if any)
        print("Output:")
        print(output)

        # Define regular expressions to extract test results
        total_test_pattern = r"test case(?:s)?: (\d+) \| (\d+) passed \| (\d+) failed"
        all_tests_passed_pattern = r"All tests passed \((\d+) assertion(?:s)? in (\d+) test case(?:s)?\)"
        all_tests_failed_pattern = r"test case(?:s)?: (\d+) \| (\d+) failed"

        #print(all_tests_passed_pattern)
        # Search for total test cases, passed test cases, and failed test cases in the output
        total_test_match = re.search(total_test_pattern, output)
        all_tests_passed_match = re.search(all_tests_passed_pattern, output)
        all_tests_failed_match = re.search(all_tests_failed_pattern, output)
        #print(all_tests_passed_match)
        # Initialize counts
        total_test_count = 0
        passed_test_count = 0
        failed_test_count = 0

        # Check if "All tests passed" line is present
        if all_tests_passed_match:
            # If "All tests passed" is found, set counts accordingly
            total_test_count = int(all_tests_passed_match.group(2))
            passed_test_count = total_test_count
        elif all_tests_failed_match:
            # If "All tests failed" is found, set counts accordingly
            total_test_count = int(all_tests_failed_match.group(1))
            failed_test_count = total_test_count
        else:
            # Parse the counts if the pattern was found
            if total_test_match:
                total_test_count = int(total_test_match.group(1))
                passed_test_count = int(total_test_match.group(2))
                failed_test_count = int(total_test_match.group(3))

        # Calculate the score as a percentage
        if total_test_count > 0:
            score = (passed_test_count / total_test_count) * 100
        else:
            score = 0

        # Round off the result to two decimal places
        rounded_score = round(score, 2)

        # Display the rounded score
        print(f"Total test cases: {total_test_count}")
        print(f"Passed test cases: {passed_test_count}")
        print(f"Failed test cases: {failed_test_count}")
        print(f"Score: {rounded_score}%")

        # Calculate the score based on the number of passed tests
        total_tests = total_test_count
        failed_tests = failed_test_count
        passed_tests = passed_test_count
        # Write prints to a file
        with open(tc_file, "w") as file:
            file.write("STDOUT:\n")
            file.write(output)
            file.write("\nSTDERR:\n")
            file.write(errors)
            file.write("\nTEST CASES RESULT: \n")
            file.write(f"Total test cases: {total_test_count}\n")
            file.write(f"Passed test cases: {passed_test_count}\n")
            file.write(f"Failed test cases: {failed_test_count}\n")
            file.write(f"Score: {rounded_score}%\n")
            if total_tests == 0 and failed_tests == 0 and passed_tests == 0:
                result = 0.0
                file.write(f"Final Result: {result}\n")
            else:
                marks = functionality_scaled_marks
                result = (passed_tests / total_tests) * marks
                #print(result)
                result = round(result, 2)
                file.write(f"Final Result: {result}\n")
        if total_tests == 0 and failed_tests == 0 and passed_tests == 0:
            result = 0.0
            return result
        else:
            marks = functionality_scaled_marks
            result = (passed_tests / total_tests) * marks
            #print(result)
            result = round(result, 2)
            # Return the result or handle it as needed
            print(f"Final Result: {result}")
            return result
        print(path_tc_file)
    except Exception as e:
        # Handle any unexpected exceptions here
        print(f"An error occurred: {str(e)}")
        # You can log the error, raise an exception, or handle it as needed.
        return 0.0
        
    
def test_cases():
    selection = input("Do you want to run testcases with given test.cpp file? [y/n]")
    if selection.lower() == 'y' or selection.lower() == "yes":
        try:
            data = read_cached_results()
            github_repo_prefix=include.global_vars.github_repo_prefix + "-"
            evaluation_path=include.global_vars.evaluation_path 
            source_file = f"{evaluation_path}/{include.global_vars.github_repo_prefix}/test.cpp"
            folder_score=0
            # Define the prefix for the folders
            folder_prefix = github_repo_prefix

            # Get the current working directory
            current_directory = os.getcwd()

            # Iterate over all subdirectories in the current directory
            for dir_name in os.listdir(evaluation_path):
                dir_path = os.path.join(evaluation_path, dir_name)
                if dir_name.startswith(github_repo_prefix):
                    student_name = dir_name[len(github_repo_prefix):]  # Extract the student's name
                # Check if the item is a directory and has the specified prefix
                if os.path.isdir(dir_path) and dir_name.startswith(folder_prefix):
                    print(f"Processing folder: {dir_name}")

                    # Change the working directory to the folder
                    new_directory = os.path.join(evaluation_path, dir_name)
                    destination_path = os.path.join(new_directory, 'test.cpp')
                    print(destination_path)
                    # Check if the file already exists in the destination directory
                    if os.path.exists(destination_path):
                        # If the file exists, remove it before copying the new one
                        #os.remove(destination_path)
                        renamed_path = os.path.join(new_directory, 'test_studentfile.cpp')
                        os.rename(destination_path, renamed_path)
                    # Copy the file to the new directory
                    shutil.copy(source_file, destination_path)
                    # Change the working directory to the folder
                    os.chdir(dir_path)

                    # Run tests for the folder
                    folder_score = run_tests_for_folder(dir_path, f"{include.global_vars.github_repo_prefix}_given_test_cases.txt", "make test")
                    print(f"Score for folder {dir_name}: {folder_score}")
                    # print(total_marks)
                    new_entry = {
                                    "githubUser": student_name,
                                    "functionality_marks": folder_score
                                }
                    
                    for entry in data:
                        if entry["githubUser"] == student_name:
                            entry.update(new_entry)
                            break
                    else:
                        # If the entry doesn't exist, append the new entry
                        data.append(new_entry)
                    '''
                    if student_name in data:
                        data[student_name]['functionality_marks']= folder_score
                    else:
                        data[student_name] = {'functionality_marks': folder_score}
                    '''
                    # Change back to the original working directory
                    os.chdir(current_directory)
                    
            write_cached_results(data)
            os.system('clear') # clear screen
            print("Functionality checked with given test cases")
        except Exception as e:
            print("Functionality NOT checked with given test cases")
    selection = input("Do you want to run testcases with hidden test.cpp file? [y/n]")
    if selection.lower() == 'y' or selection.lower() == "yes":
        try:
            '''
            try:
                # Copy the file to the destination directory
                shutil.copy(include.global_vars.evaluation_path+"/"+include.global_vars.github_repo_prefix+"/test.cpp", include.global_vars.evaluation_path)
                print("File copied successfully.")
            except FileNotFoundError:
                print("Source file not found.")
            '''
            data = read_cached_results()
            github_repo_prefix=include.global_vars.github_repo_prefix + "-"
            evaluation_path=include.global_vars.evaluation_path 
            source_file = evaluation_path+'/test_h.cpp'
            folder_score=0
            # Define the prefix for the folders
            folder_prefix = github_repo_prefix

            # Get the current working directory
            current_directory = os.getcwd()
            
            # Iterate over all subdirectories in the current directory
            for dir_name in os.listdir(evaluation_path):
                dir_path = os.path.join(evaluation_path, dir_name)
                if dir_name.startswith(github_repo_prefix):
                    student_name = dir_name[len(github_repo_prefix):]  # Extract the student's name
                # Check if the item is a directory and has the specified prefix
                if os.path.isdir(dir_path) and dir_name.startswith(folder_prefix):
                    print(f"Processing folder: {dir_name}")
        
                    # Change the working directory to the folder
                    new_directory = os.path.join(evaluation_path, dir_name)
                    destination_path = os.path.join(new_directory, 'test_h.cpp')
                    print(destination_path)
                    # Check if the file already exists in the destination directory
                    if os.path.exists(destination_path):
                        # If the file exists, remove it before copying the new one
                        os.remove(destination_path)
                    
                    # Copy the file to the new directory
                    shutil.copy(source_file, destination_path)
                    os.chdir(dir_path)
                    # Run tests for the folder
                    folder_score = run_tests_for_folder(dir_path, f"{include.global_vars.github_repo_prefix}_replaced_test_cases.txt", "make test_h")
                    print(f"Score for folder {dir_name}: {folder_score}")
                    # print(total_marks)
                    new_entry = {
                                    "githubUser": student_name,
                                    "functionality_marks_RT": folder_score
                                }
                    
                    for entry in data:
                        if entry["githubUser"] == student_name:
                            entry.update(new_entry)
                            break
                    else:
                        # If the entry doesn't exist, append the new entry
                        data.append(new_entry)
                    '''
                    if student_name in data:
                        data[student_name]['functionality_marks_RT']= folder_score
                    else:
                        data[student_name] = {'functionality_marks_RT': folder_score}
                    '''
                    # Change back to the original working directory
                    os.chdir(current_directory)
            write_cached_results(data)
            os.system('clear') # clear screen
            print("Functionality checked with replaced test cases")
        except Exception as e:
            print("Functionality NOT checked with replaced test cases")
            print(f"Please place file test.cpp in: {include.global_vars.evaluation_path}")
    
def automatic_checking():
    
    options = ["Results Checking - (Ensure answers.txt is placed in the evaluation folder)",
               "Test Cases for entire class"]
    for index, option in enumerate(options):
        print(f"{index}: {option}")
    selection = input("Select the index [0,1]: ")
    os.system('clear') # clear screen
    if int(selection) == 0:
    # Compare results with answers.txt
        result_checking()
    # store results locally in json for synching to excel google sheet later
    elif int(selection) == 1:
        test_cases()


def evaluate_single_student(github_user):
    selection = input("Do you want to run testcases with given test.cpp file? [y/n]")
    if selection.lower() == 'y' or selection.lower() == "yes":
        
        if not github_user:
            print("No username entered.")
            return

        try:
            github_repo_prefix = include.global_vars.github_repo_prefix + "-"
            evaluation_path = include.global_vars.evaluation_path
            folder_name = github_repo_prefix + github_user
            dir_path = os.path.join(evaluation_path, folder_name)
            
            if not os.path.isdir(dir_path):
                print(f"No folder found for GitHub user: {folder_name}")
                return

            # Source test file
            source_file = os.path.join(evaluation_path, include.global_vars.github_repo_prefix, "test.cpp")
            destination_path = os.path.join(dir_path, "test.cpp")

            # Backup any existing test.cpp
            if os.path.exists(destination_path):
                renamed_path = os.path.join(dir_path, "test_studentfile.cpp")
                os.rename(destination_path, renamed_path)

            # Copy new test.cpp
            shutil.copy(source_file, destination_path)

            # Run tests
            print(f"Running given tests in {folder_name} ...")
            current_dir = os.getcwd()
            os.chdir(dir_path)
            functionality_score = run_tests_for_folder(dir_path, f"{include.global_vars.github_repo_prefix}_given_test_cases.txt", "make test")
            os.chdir(current_dir)

            # Store result
            result = {
                "githubUser": github_user,
                "functionality_marks": functionality_score
            }
            data = read_cached_results()
            for entry in data:
                if entry["githubUser"] == github_user:
                    entry.update(result)
                    break
            else:
                data.append(result)

            write_cached_results(data)
            # Save result in JSON file (e.g., single_result.json)
            with open(f"{include.global_vars.evaluation_path}/single_result.json", "w") as f:
                json.dump(result, f, indent=4)

            print("Result saved to single_result.json:")
            print(result)

        except Exception as e:
            print("Error during evaluation:", str(e))
    selection = input("Do you want to run testcases with hidden test.cpp file? [y/n]")
    if selection.lower() == 'y' or selection.lower() == "yes":
        try:
            github_repo_prefix = include.global_vars.github_repo_prefix + "-"
            evaluation_path = include.global_vars.evaluation_path
            folder_name = github_repo_prefix + github_user
            dir_path = os.path.join(evaluation_path, folder_name)
            if not os.path.isdir(dir_path):
                print(f"No folder found for GitHub user: {github_user}")
                return
            # Source test_h.cpp file to be copied
            source_file = os.path.join(evaluation_path, "test_h.cpp")
            print(source_file)
            destination_path = os.path.join(dir_path, "test_h.cpp")

            # Remove existing test_h.cpp if it exists
            if os.path.exists(destination_path):
                os.remove(destination_path)

            # Copy new test_h.cpp to student directory
            shutil.copy(source_file, destination_path)

            # Run the test command
            print(f"Running hidden test cases for {folder_name} ...")
            current_dir = os.getcwd()
            os.chdir(dir_path)

            score = run_tests_for_folder(
                dir_path,
                f"{include.global_vars.github_repo_prefix}_replaced_test_cases.txt",
                "make test_h"
            )

            os.chdir(current_dir)

            # Prepare and update result
            result = {
                "githubUser": github_user,
                "functionality_marks_RT": score
            }

            data = read_cached_results()
            for entry in data:
                if entry["githubUser"] == github_user:
                    entry.update(result)
                    break
            else:
                data.append(result)

            write_cached_results(data)
            result_path = os.path.join(include.global_vars.evaluation_path, "single_result.json")

            # Load the existing single_result.json
            if os.path.exists(result_path):
                with open(result_path, "r") as f:
                    result = json.load(f)
            else:
                result = {}

            # Update or add functionality_marks_RT
            result["githubUser"] = github_user  # Ensure correct username is there
            result["functionality_marks_RT"] = score

            # Save the updated result back to the file
            with open(result_path, "w") as f:
                json.dump(result, f, indent=4)

            print("Result saved to single_result_rt.json")
            print(result)
        except Exception as e:
            print("Error during evaluation:", str(e))