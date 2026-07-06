#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jun 23 13:00:00 2025

@author: rahmed
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from tabulate import tabulate
import os

def generate_course_report(filename):
    print("reading:", filename)

    sheet_name = 'Marks & Grades'
    header_rows = 7
    grade_letters = ['A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D+', 'D', 'F', 'W', 'I']
    results_folder = 'results_output'

    if not os.path.exists(results_folder):
        os.makedirs(results_folder)

    # Extract course and teacher name
    data_full = pd.read_excel(filename)
    course = data_full.iloc[0, 0]
    teacher = data_full.iloc[1, 0]

    course = course[course.index('Course :') + 9: course.index(' - ')]
    teacher = teacher[teacher.index('Teacher :') + 9: teacher.index(' , ')].replace(' ', '')

    # Read marks and grades data
    data = pd.read_excel(filename, sheet_name, header=5)
    grades = data['Grade'].values
    scores = data['Total'].values

    print(course, teacher)

    grade_scores = {}
    mean, sd = np.mean(scores), np.std(scores)
    labels, x, y, w = [], [], [], []
    grades_unassigned = ''

    for g in grade_letters:
        gs = scores[grades == g]
        grade_scores[g] = gs
        if len(gs) > 0:
            x.append(np.mean(gs))
            y.append(len(gs))
            w.append(max(gs) - min(gs) if len(gs) > 1 else 1)
            labels.append(g)
        else:
            grades_unassigned += g + ' '

    if grades_unassigned != '':
        x.append(20)
        y.append(0)
        w.append(3)
        labels.append(grades_unassigned)

    # Plotting
    plt.close('all')
    fig, ax = plt.subplots()
    bars = ax.bar(np.array(x), np.array(y), width=w, color='black')
    for i, bar in enumerate(bars):
        plt.text(x[i], y[i], labels[i], ha='center', va='bottom')

    mod_grade = max(y)
    plt.vlines(mean, 0, mod_grade, color='red', linestyles='--')
    plt.vlines([mean + sd, mean - sd, mean + 2 * sd, mean - 2 * sd], 0, mod_grade, color='orange', linestyles='--')
    plt.ylim(-3, mod_grade + 2)
    plt.title(course)
    plt.grid()

    output_prefix = f'{results_folder}/{course}_{teacher}'
    plt.savefig(f'{output_prefix}.png')

    # Write table output
    df_for_printing = data[['Registration No.', 'Student', 'Total', 'Grade']].sort_values(by='Total', ascending=False)
    df_for_printing['diff'] = df_for_printing['Total'].diff()
    grade_list = tabulate(df_for_printing, tablefmt='psql', showindex=False,
                          headers=['Reg Number', 'Name', 'Marks', 'Grade', 'Diff'])

    with open(f'{output_prefix}.txt', 'w') as f:
        f.write(f'{course} {teacher}\n\n{grade_list}')

# To run from command line
if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python script.py <input_excel_file>")
        sys.exit(1)
    generate_course_report(sys.argv[1])
