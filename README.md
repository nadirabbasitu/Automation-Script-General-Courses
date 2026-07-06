
# Automated Grading and Evaluation


sudo chmod 777 -R Test_Cases_28_August/<br>
chmod 600 ~/.ssh/id_ed25519<br>
chmod 700 ~/.ssh<br>
pip install gitpython

## Steps to Transfer Python Project from One System to Another 
Export from your system <br>
pip3 freeze > requirements.txt<br>
2nd System<br>
sudo apt install python3-pip<br>
sudo apt install python3.10-venv<br>
python3 -m venv myenv<br>
source myenv/bin/activate<br>
pip3 install -r requirements.txt<br>
deactivate<br>

## How to Set Up GH Github Classroom
sudo apt install gh<br>
gh extension install github/gh-classroom<br>
upgrade:<br>
gh extension upgrade github/gh-classroom<br>
Add new ssh key in  your account<br>
https://docs.github.com/en/enterprise-cloud@latest/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent<br>
git config --global credential.helper cache <br>
Note: first time it will ask for authentication
## Install the Required Libraries
Update the repository package list by running the following command in the terminal:<br>

sudo apt update

<b>Step 1:</b> Install Python: <br>

Download and install Python from Python website.<br>

<b>Step 2:</b> Open Terminal:<br>

Open Command Prompt (Windows) or Terminal (macOS, Linux).<br>

<b>Step 3:</b> Install Libraries:<br>

Run these commands one by one:<br>

1. Install requests and beautifulsoup4 (for web scraping):<br>
   <b>pip install requests beautifulsoup4</b><br>
2. Install gspread and oauth2client (for Google Sheets):<br>
  <b> pip install gspread oauth2client</b><br>

<b>Step 4:</b> Verify Installation:<br>

Check if libraries are installed by running:<br>

<b>python -c "import requests, bs4, gspread, oauth2client"</b><br>

If there's no output, installation is successful.<br>

Remember to use python3 and pip3 if needed.<br>

You're all set! You can use these libraries in your Python projects now.<br>



## Steps for Configuration:

Update the configuration in evaluation file <b>e.g evaluation.py</b>, Change the following information:<br>

<b> github_username</b> = "nadirabbsitu"  <br>
<b> github_ssh_key </b>= "ghp_72yVOK8Ulfrmd0X4yERwp6ggiRC2375f9G" <br>
<b> github_repo_prefix </b>= "2023-summer-oop-week6-labtask1-"  <br>
<b> github_organization </b>= "Summer-ITU-OOP"  <br>
<b> google_sheet_name </b>= "Auto_Marking_Labs"  <br>
<b> google_sheet_tab </b>= "Lab18" <br>
<b>credentials_file_path</b> = "skilful-bearing-365809-9b30799d0255.json"<br>
<b> plagiarism_cut </b>= 30  <br>
<b> plagiarism_moss_userid </b>= 52596240 <br>

## Steps for Connecting Python with Google Sheets

To connect Python with Google Sheets, you can use the Google Sheets API along with the gspread library. This library allows you to interact with Google Sheets from your Python code. Here are the steps to connect Python with your Google Sheet:<br>

Set Up Google Sheets API and Credentials:<br>

i. Go to the <b>Google Developers Console</b> https://console.cloud.google.com/apis/dashboard <br>
ii. Create a new project or select an existing project.<br>
iii. Enable the Google Sheets API for your project.<br>
iv. Create credentials for the API. Choose "Desktop app" as the type of application.<br>
v. Download the credentials JSON file and keep it secure.<br>

### Create a New Project<br>
Navigate to Google Developers Console and click on ‘Create Project’.<br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/4b49bbe8-779f-4ffb-b0c5-215b4aaa5c59)<br>

For explanation purposes, we have created a project called ‘Gsheet Reader’ for our gspread Python Tutorial. You can also do it by filling in the required fields as shown in the below image and clicking the ‘Create’ button. <br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/3407ba6a-4a6b-4f07-81bc-d9563a7cb8aa)<br>

### Enable API & Services <br>
As the project has been created, you will see a new option to ‘Enable APIs and Services’ as shown below. You’ll have to click on it to add the Google Sheet API.<br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/d2f1eaea-614b-4cae-97b5-0391e3847208)<br>

There will be a list of APIs and you can enter an appropriate keyword such as ‘sheet’ in the search bar and select the ‘Google Sheets API’.<br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/ca58ee54-b8c2-4da4-8f41-45eb95720a42)<br>

You can then click the ‘Enable’ button from the Product Details page.<br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/d239072e-0a51-444a-a743-c0cd984a5d7b)<br>

### Create Credentials:<br>
Google Sheets API will now appear in your Enabled APIs & Services tab. You will see 3 sections namely Metrics, Quotas, and Credentials under it. So the next step in our gspread Python Tutorial would be to see how to create the required credentials to access the Google Sheet API.<br>

So click the ‘Create Credentials’ button and follow the below steps.<br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/71e46825-a0a1-4cb6-b0ea-39e4d91d7e35)<br>

### Credential Type<br>

Select ‘Google Sheets API’ in the ‘Select an API’ drop-down<br>
Select the ‘Application Data’ radio button, and<br>
Choose the ‘No, I’m not using them’ option in the last question.<br>
Click ‘NEXT’.<br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/374363b4-a855-4162-affc-8a888c81d497)<br>


### Service Account Details<br>
After which, you’ll have to enter the Service account name & Service account ID in the respective fields and click the ‘CREATE AND CONTINUE’ button.<br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/25a657fe-e260-40fe-a65a-04a5c73d152c)<br>

### Grant Access<br>
Now, you’ll have to specify the level of access you are going to provide for the service account.<br>

Click on ‘Select a Role’ and select ‘Editor’ under the ‘Basic’ section. Based on your needs, you can choose whichever role will be the aptest.<br>

Press ‘CONTINUE’ and leave the other optional fields and click DONE.<br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/0ae4bf3b-2bc6-4522-bf05-3bfeadd54ca1)<br>

You will now be able to see the newly created Service account under the Credentials section.<br>
![image](https://github.com/nadirabbasitu/Automation/assets/91781236/cb8f2bdd-9689-4747-81e5-a6b09498c747)<br>

Under the Keys Section, you can click on ‘ADD KEY’ and choose ‘Create new key’ to create a credential secret key.<br>
![image](https://github.com/nadirabbasitu/Automation/assets/91781236/6548b13a-c5d0-4acf-acbf-ea8a2ba00a0b)<br>
There are two key types, and as suggested by Google, it is better to choose the JSON key type. After making the selection, click the ‘CREATE’ button.<br>
![image](https://github.com/nadirabbasitu/Automation/assets/91781236/efd98642-bda9-4221-b0c0-ac74ad849ba2)<br>
Once you click the button, the key will be downloaded to your computer. Please make sure to not share this file with anyone else and keep it safe.<br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/02c64bb1-5a08-4cc5-bb2f-8ba776093cb1)<br>

<b>Tip: </b> It will be helpful if you rename the file to credentials.json as it will be easy for you to remember the file name.<br>

<b>Reference Link: </b> https://codoid.com/automation-testing/gspread-python-tutorial/

## Steps for Running the Script:
1. Clone the respository.
2. Run the Evaluation File on CMD Terminal using the command e.g python3 evaluation.py
3. Input the required information for specific operation<br>

![image](https://github.com/nadirabbasitu/Automation/assets/91781236/1fbe9651-998a-44a3-aae8-04a535acdfa2)

