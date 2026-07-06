# importing libraries
import os
import subprocess
import requests
from bs4 import BeautifulSoup
# importing global variables
import include.global_vars
import include.automatic_checking

def plagiarism_checking ():
    os.system('clear')
    print("Plagiarism Checking ...")
    data = include.automatic_checking.read_cached_results()
    
    command1 = f'find . -type d -name "{include.global_vars.github_repo_prefix}-*" -exec basename {{}} \\; | sed "s/^\\({include.global_vars.github_repo_prefix}\\)//" | sed "s/^-//" > {include.global_vars.evaluation_path}/students_clean.txt'

    subprocess.run(command1, shell=True, check=True)
    # subprocess.run(["bash","moss.pl",plagiarism_moss_userid])
    subprocess.run("chmod +x moss.pl", shell=True)
    # Run the moss.pl command and redirect the output to the plagiarism_resp.txt file
    command = "./moss.pl -l cc -e "+str(include.global_vars.plagiarism_moss_userid) +" -d "+include.global_vars.evaluation_path+"/*/*.cpp "+include.global_vars.evaluation_path+"/*/*.h > "+include.global_vars.evaluation_path+"/plagiarism_resp.txt"
    #command = "./moss.pl -l cc -e "+str(plagiarism_moss_userid) +" -d "+evaluation_path+"/*/*.txt > "+evaluation_path+"/plagiarism_resp.txt"
    subprocess.run(command,shell=True)

    students_file = include.global_vars.evaluation_path+"/students_clean.txt"  # Replace with the path to your "students.txt" file
    plagiarism_file = include.global_vars.evaluation_path+"/plagiarism_resp.txt"  # Replace with the path to your "plagiarism_resp.txt" file
    output_file = include.global_vars.evaluation_path+"/plagiarism_detected_for_files.txt"  # Replace with the desired output file name

    # Read the names of the students from the file
    with open(students_file, "r") as file:
        student_names = file.read().splitlines()

    # Read the URL from the last line of the plagiarism file
    with open(plagiarism_file, "r") as file:
        lines = file.readlines()
        url = lines[-1].strip()  # Get the last line and remove leading/trailing whitespaces

    # Send a GET request to the URL
    response = requests.get(url)

    # Check if the request was successful (status code 200)
    if response.status_code == 200:
        # Get the content of the response
        content = response.text

        # Store the detected plagiarism results
        detected_results = []

        # Search for the student names in the content
        for student_name in student_names:
            # Construct the search pattern dynamically
            search_pattern = f"{student_name}/ ("

            # Find the position of the search pattern in the content
            start_index = content.find(search_pattern)
            if start_index != -1:
                # Extract the percentage associated with the student name
                end_index = content.find("%", start_index)
                if end_index != -1:
                    percentage = int(content[start_index + len(search_pattern):end_index].strip())
                    plag_cut = input("Enter Plagiarism Cut")
                    if percentage > plag_cut:
                        new_entry = {
                                        "githubUser": student_name,
                                        "plagiarism": "Yes"
                                    }
                        
                        for entry in data:
                            if entry["githubUser"] == student_name:
                                entry.update(new_entry)
                                break
                        else:
                            # If the entry doesn't exist, append the new entry
                            data.append(new_entry)
                    else:
                        new_entry = {
                                        "githubUser": student_name,
                                        "plagiarism": "No"
                                    }
                        
                        for entry in data:
                            if entry["githubUser"] == student_name:
                                entry.update(new_entry)
                                break
                        else:
                            # If the entry doesn't exist, append the new entry
                            data.append(new_entry)
                    # Store the detected result
                    '''
                    if student_name in data:
                        data[student_name]['plagiarism'] = "True"
                        data[student_name]['max_plagiarism_percentage'] = percentage
                    else:
                        data[student_name] = {'plagiarism': "True",
                                              'max_plagiarism_percentage':percentage}
                    '''
                    detected_result = f"{student_name} = {percentage}%"
                    detected_results.append(detected_result)

        # Print the detected results
        for result in detected_results:
            print(result)

        # Write the detected results to the output file
        with open(output_file, "w") as file:
            file.write("\n".join(detected_results))
    else:
        print("Failed to fetch the content from the URL.")
    include.automatic_checking.write_cached_results(data)


def plagiarsim_files_downloading ():
    os.system('clear')
    print("Plagiarism Files Downloading ...")
    
    plagiarism_file = include.global_vars.evaluation_path+"/plagiarism_resp.txt"
    download_folder = include.global_vars.evaluation_path+"/downloads/"  # Specify the folder where the files will be downloaded

    # Read the URL from the last line of the plagiarism file
    with open(plagiarism_file, "r") as file:
        lines = file.readlines()
        moss_url = lines[-1].strip()  # Get the last line and remove leading/trailing whitespaces

    # Read the HTML content from the file or a URL
    html_content = requests.get(moss_url).text

    # Create a BeautifulSoup object
    soup = BeautifulSoup(html_content, "html.parser")

    # Find all <a> tags to extract URLs and desired texts
    links_and_texts = []
    for link in soup.find_all("a"):
        href = link.get("href")
        text = link.text.strip()
        links_and_texts.append((href, text))

    # Read the student names and percentages from the file
    with open(include.global_vars.evaluation_path+"/plagiarism_detected_for_files.txt", "r") as file:
        for line in file:
            # Remove leading/trailing whitespaces and newline characters
            line = line.strip()

            # Split the line into student name and percentage
            student_name, percentage = line.split(" = ")

            # Replace "=" with "/"
            student_name = student_name.replace("=", "/")
            stringab = include.global_vars.github_repo_prefix+"-"

            # Create the desired text and link for the student
            desired_text = include.global_vars.evaluation_path+"/"+stringab + student_name + f"/ ({percentage})"
            print(desired_text)
            desired_link = None

            # Find the link with the desired text
            for link, text in links_and_texts:
                if text == desired_text:
                    desired_link = link
                    print(desired_link)
                    break

            # Download the HTML page using wget
            if desired_link:
                wget_command = f"wget --recursive --no-clobber --page-requisites " \
                               f"--html-extension --convert-links " \
                               f"--restrict-file-names=windows " \
                               f"--domains moss.stanford.edu " \
                               f"--no-parent " \
                               f"-e robots=off " \
                               f"-P {download_folder} {desired_link}"  # Include the path for file download

                # Extract the file name from the desired link
                file_name = os.path.basename(desired_link)

                # Download the file using wget
                subprocess.run(wget_command, shell=True)

                # Rename the downloaded file with the desired text
                            
                download_fold = include.global_vars.evaluation_path+"/downloads/moss.stanford.edu/results"

                folder_paths = []

                for root, dirs, files in os.walk(download_fold):
                    for directory in dirs:
                        folder_path = os.path.join(root, directory)
                        folder_paths.append(folder_path)

                # Further usage of the folder_paths variable
                for folder_path in folder_paths:
                    download_fold = folder_path
                    # Perform additional operations with the folder_path variable


                
                print(download_fold)
                print(file_name)
                old_file_path = os.path.join(download_fold, file_name)
                
                print("Old File Path: ",old_file_path)
                new_file_name = desired_text.replace(" ", " ") + os.path.splitext(file_name)[1]
                new_file_name = new_file_name.replace(stringab, "")
                new_file_name = new_file_name.replace("/", "")
                new_file_name = new_file_name.replace(" ", "_")
                # Output: "nadirabbasitu_(71percent).html"
                print(new_file_name)
                new_file_path = os.path.join(download_fold, new_file_name)
                print("New File Path: ", new_file_name)
                os.rename(old_file_path, new_file_path)
                
                print(f"File downloaded and renamed for {desired_text}")
            else:
                print(f"Failed to download file for {desired_text}")

import re

def extract_percentages(result):
    # Use a regular expression to find all percentages in the string
    percentages = re.findall(r'(\d+)%', result)
    # Convert the percentages to integers
    return [int(p) for p in percentages]

def appendMatch(data, student, result, threshold=15):
    # Extract the percentages from the result string
    percentages = extract_percentages(result)
    #print(f"Percentages extracted: {percentages}")
    
    # Check if any percentage is below the threshold
    if any(p < threshold for p in percentages):
        #print(f"Ignoring result due to low percentage: {result}")
        return data  # Return the original data unchanged

    #print(f"Appending result: {result}")
    new_entry = {
        "githubUser": student,
    }

    for entry in data:
        if entry["githubUser"] == student:
            # Update the existing entry by appending the new result
            if "plagiarism_matches" in entry:
                entry["plagiarism_matches"].append(result)
            else:
                entry["plagiarism_matches"] = [result]
            break
    else:
        # If the entry doesn't exist, create a new one
        new_entry["plagiarism_matches"] = [result]
        data.append(new_entry)
    return data  # Return the modified data



def plagiarism_match_checking():
    os.system('clear')
    print("Plagiarism Match Checking ...")
    
    data = include.automatic_checking.read_cached_results()

    # Make moss.pl executable
    subprocess.run("chmod +x moss.pl", shell=True)
    
    # Run the moss.pl command
    command = (
        "./moss.pl -l cc -e "
        + str(include.global_vars.plagiarism_moss_userid)
        + " -d " + include.global_vars.evaluation_path
        + "/*/*.cpp " + include.global_vars.evaluation_path
        + "/*/*.h > " + include.global_vars.evaluation_path
        + "/plagiarism_resp.txt"
    )
    subprocess.run(command, shell=True)

    students_file = include.global_vars.evaluation_path + "/students_clean.txt"
    plagiarism_file = include.global_vars.evaluation_path + "/plagiarism_resp.txt"
    output_file = include.global_vars.evaluation_path + "/plagiarism_detected_for_files.txt"

    with open(students_file, "r") as file:
        student_names = file.read().splitlines()

    with open(plagiarism_file, "r") as file:
        lines = file.readlines()
        url = lines[-1].strip()

    response = requests.get(url)
    if response.status_code == 200:
        content = response.content
        soup = BeautifulSoup(content, "html.parser")
        rows = soup.find_all("tr")

        detected_results = []
        github_repo_prefix = include.global_vars.github_repo_prefix + "-"

        for row in rows[1:]:
            columns = row.find_all("td")
            if len(columns) >= 2:
                file_1 = columns[0].find("a").text.strip()
                file_2 = columns[1].find("a").text.strip()

                try:
                    percentage_1 = int(file_1.split("(")[-1].split(")")[0].strip('%'))
                except ValueError:
                    percentage_1 = None

                try:
                    percentage_2 = int(file_2.split("(")[-1].split(")")[0].strip('%'))
                except ValueError:
                    percentage_2 = None

                # Ensure github_repo_prefix is in the filename before splitting
                if github_repo_prefix in file_1 and github_repo_prefix in file_2:
                    student_name_1 = file_1.split(github_repo_prefix)[1].split("/")[0]
                    student_name_2 = file_2.split(github_repo_prefix)[1].split("/")[0]
                    
                    result = f"{student_name_1} = {percentage_1}%, {student_name_2} = {percentage_2}%"
                    data = appendMatch(data, student_name_1, result)
                    data = appendMatch(data, student_name_2, result)
                    
                    detected_results.append(result)
                else:
                    print(f"Error: Prefix '{github_repo_prefix}' not found in one of the files: '{file_1}', '{file_2}'")

        for result in detected_results:
            print(result)

        with open(output_file, "w") as file:
            file.write("\n".join(detected_results))
            
        include.automatic_checking.write_cached_results(data)
    else:
        print("Failed to fetch the content from the URL.")
