# importing libraries
import os
import re
import json
# importing global variables
import include.automatic_checking
import include.global_vars
#*****************Checking Comments in the Code Section Started*************

# Function to count single-line and multi-line comments in a file
def count_comments_in_file(file_path):
    single_line_comment_pattern = r'\/\/[^\n]*'
    multi_line_comment_pattern = r'\/\*[\s\S]*?\*\/'

    with open(file_path, 'r') as file:
        content = file.read()
        single_line_comments = re.findall(single_line_comment_pattern, content)
        multi_line_comments = re.findall(multi_line_comment_pattern, content)
        
        return len(single_line_comments), len(multi_line_comments)

# Function to search for .cpp and .h files in a directory
def search_files_in_directory(directory):
    cpp_files = []
    h_files = []
    
    for evaluation_path, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".cpp"):
                cpp_files.append(os.path.join(evaluation_path, file))
            elif file.endswith(".h"):
                h_files.append(os.path.join(evaluation_path, file))
    
    return cpp_files, h_files

def comments_checking_entire_class():
        data = include.automatic_checking.read_cached_results()
        print("Code Comments Checking ...")
        try:
            total_comments = 0
            for root, dirs, files in os.walk(include.global_vars.evaluation_path):
                for dir_name in dirs:
                    if dir_name.startswith(include.global_vars.github_repo_prefix + "-"):
                        github_repo_prefix = include.global_vars.github_repo_prefix + "-"
                        student_name = dir_name[len(github_repo_prefix):]  # Extract the student's name
                        directory = os.path.join(include.global_vars.evaluation_path, dir_name)
                        cpp_files, h_files = search_files_in_directory(directory)
                        single_line_sum = 0
                        multi_line_sum = 0
                        
                        if not cpp_files and not h_files:
                            print(f"No .cpp or .h files found in {directory}")
                        else:
                            print(f"Directory: {directory}")
                            if cpp_files:
                                print(f"  .cpp files:")
                                for cpp_file in cpp_files:
                                    # Skip test.cpp
                                    if os.path.basename(cpp_file) in ["test.cpp", "test_h.cpp", "test_studentfile.cpp"]:
                                        print(f"    Skipping {cpp_file}")
                                        continue
                                    
                                    single_line_count, multi_line_count = count_comments_in_file(cpp_file)
                                    single_line_sum += single_line_count
                                    multi_line_sum += multi_line_count
                                    print(f"    {cpp_file}:")
                                    print(f"      Single-line comments: {single_line_count}")
                                    print(f"      Multi-line comments: {multi_line_count}")
                            if h_files:
                                print(f"  .h files:")
                                for h_file in h_files:
                                    single_line_count, multi_line_count = count_comments_in_file(h_file)
                                    single_line_sum += single_line_count
                                    multi_line_sum += multi_line_count
                                    print(f"    {h_file}:")
                                    print(f"      Single-line comments: {single_line_count}")
                                    print(f"      Multi-line comments: {multi_line_count}")
                            total_comments = single_line_sum + multi_line_sum
                            print(f"  Total comments: {total_comments}")
                            comment_marks = 0
                            if total_comments >= 8:
                                comment_marks = 5
                            else:
                                comment_marks = 0
                            new_entry = {
                                "githubUser": student_name,
                                "code_comments_marks": comment_marks
                            }
                            
                            for entry in data:
                                if entry["githubUser"] == student_name:
                                    entry.update(new_entry)
                                    break
                            else:
                                # If the entry doesn't exist, append the new entry
                                data.append(new_entry)
                            include.automatic_checking.write_cached_results(data)
                
            os.system('clear')    
            print("Code comments checked successfully")
        except Exception as e:
            print("Code comments NOT checked successfully")


def comments_checking_single_student(github_user):
    os.system('clear')
    data = include.automatic_checking.read_cached_results()
    print("Code Comments Checking for Single Student ...")
    if not github_user:
        print("No username entered.")
        return

    try:
        github_repo_prefix = include.global_vars.github_repo_prefix + "-"
        folder_name = github_repo_prefix + github_user
        directory = os.path.join(include.global_vars.evaluation_path, folder_name)

        if not os.path.isdir(directory):
            print(f"No folder found for GitHub user: {github_user}")
            return

        cpp_files, h_files = search_files_in_directory(directory)
        single_line_sum = 0
        multi_line_sum = 0

        if not cpp_files and not h_files:
            print(f"No .cpp or .h files found in {directory}")
        else:
            print(f"Directory: {directory}")
            if cpp_files:
                print(f"  .cpp files:")
                for cpp_file in cpp_files:
                    # Skip test files
                    if os.path.basename(cpp_file) in ["test.cpp", "test_h.cpp", "test_studentfile.cpp"]:
                        print(f"    Skipping {cpp_file}")
                        continue
                    single_line_count, multi_line_count = count_comments_in_file(cpp_file)
                    single_line_sum += single_line_count
                    multi_line_sum += multi_line_count
                    print(f"    {cpp_file}:")
                    print(f"      Single-line comments: {single_line_count}")
                    print(f"      Multi-line comments: {multi_line_count}")
            if h_files:
                print(f"  .h files:")
                for h_file in h_files:
                    single_line_count, multi_line_count = count_comments_in_file(h_file)
                    single_line_sum += single_line_count
                    multi_line_sum += multi_line_count
                    print(f"    {h_file}:")
                    print(f"      Single-line comments: {single_line_count}")
                    print(f"      Multi-line comments: {multi_line_count}")

            total_comments = single_line_sum + multi_line_sum
            print(f"  Total comments: {total_comments}")

            comment_marks = 5 if total_comments >= 8 else 0

            # Update or insert entry in cached results
            new_entry = {
                "githubUser": github_user,
                "code_comments_marks": comment_marks
            }

            for entry in data:
                if entry["githubUser"] == github_user:
                    entry.update(new_entry)
                    break
            else:
                data.append(new_entry)

            include.automatic_checking.write_cached_results(data)
            result_path = os.path.join(include.global_vars.evaluation_path, "single_result.json")

            # Load the existing single_result.json
            if os.path.exists(result_path):
                with open(result_path, "r") as f:
                    result = json.load(f)
            else:
                result = {}

            # Update or add functionality_marks_RT
            result["githubUser"] = github_user  # Ensure correct username is there
            result["code_comments_marks"] = comment_marks

            # Save the updated result back to the file
            with open(result_path, "w") as f:
                json.dump(result, f, indent=4)

            print("Result saved to single_result_rt.json")
        print("Code comments checked successfully.")

    except Exception as e:
        print("Code comments NOT checked successfully:", str(e))


