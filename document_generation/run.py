import openai
from reportlab.pdfgen import canvas
from datetime import datetime

# 1. SET YOUR API KEY
openai.api_key = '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'

# 2. GET QUIZ INFO
quiz_no = input("Enter Quiz Number (e.g., Quiz 1): ")
quiz_date = input("Enter Quiz Date (e.g., 2nd July 2025): ")
course_name = input("Enter Course Name (e.g., Object Oriented Programming): ")
semester = input("Enter Semester (e.g., Summer 2025): ")

# 3. SETUP PDF
filename = f"{quiz_no.replace(' ', '_')}.pdf"
pdf = canvas.Canvas(filename)
pdf.setFont("Helvetica", 12)

# 4. HEADER
def draw_header():
    pdf.drawString(400, 800, quiz_date + "      " + quiz_no)
    pdf.drawString(400, 780, "Roll number: ______________")
    pdf.drawString(100, 760, course_name)
    pdf.drawString(100, 740, f"FoE - {semester}")

y = 700
draw_header()

# 5. GENERATE AND CONFIRM QUESTIONS
def generate_question():
    response = openai.ChatCompletion.create(
        model="gpt-4",  # or "gpt-3.5-turbo"
        messages=[
            {"role": "user", "content": "Generate a multiple-choice question related to constructor overloading in C++."}
        ]
    )
    return response['choices'][0]['message']['content']

question_count = 1

while True:
    question = generate_question()
    print(f"\nGenerated Question {question_count}:\n{question}\n")
    choice = input("Do you want to add this question to the PDF? (yes/no/stop): ").strip().lower()
    
    if choice == 'yes':
        pdf.drawString(50, y, f"Q{question_count}. {question[:100]}...")
        y -= 60
        question_count += 1
    elif choice == 'stop':
        break

# 6. SAVE PDF
pdf.save()
print(f"\nPDF saved as {filename}")
