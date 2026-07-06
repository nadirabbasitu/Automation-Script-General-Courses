import subprocess
import os
def cga_execute():
    # Get the current working directory in the Windows file system
    windows_current_directory = os.popen('cmd.exe /c "cd"').read().strip()

    windows_script_path=windows_current_directory+r"\web_automation\create_github_assignment.py"

    print("Windows current working directory:", windows_script_path)

    # Execute Windows Python script and call its function
    subprocess.run(["cmd.exe", "/C", "python", windows_script_path])

